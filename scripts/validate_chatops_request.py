#!/usr/bin/env python3
"""Validate a GitHub Issue as a typed, short-lived, owner-authored ChatOps request."""

from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import uuid
from typing import Any

OWNER_ID = 130351128
SCHEMA_VERSION = "krypton.chatops-command.v1"
ALLOWED_ACTIONS = frozenset({"CHECK_REPO", "GET_VPS_STATUS"})
TITLE_RE = re.compile(r"^\[OPS\] (CHECK_REPO|GET_VPS_STATUS)$")
REQUIRED_FIELDS = frozenset(
    {"schema_version", "request_id", "action", "issued_at", "expires_at"}
)


def parse_timestamp(value: object) -> datetime:
    if not isinstance(value, str):
        raise ValueError("TIMESTAMP_INVALID")
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("TIMESTAMP_INVALID") from exc
    if result.tzinfo is None:
        raise ValueError("TIMESTAMP_MUST_INCLUDE_TIMEZONE")
    return result.astimezone(timezone.utc)


def validate_event(event: object, *, now: datetime | None = None) -> dict[str, Any]:
    if not isinstance(event, dict):
        raise ValueError("EVENT_INVALID")
    issue = event.get("issue")
    if not isinstance(issue, dict):
        raise ValueError("ISSUE_MISSING")
    user = issue.get("user")
    if not isinstance(user, dict) or user.get("id") != OWNER_ID:
        raise ValueError("ISSUE_AUTHOR_NOT_AUTHORIZED")

    title = issue.get("title")
    if not isinstance(title, str):
        raise ValueError("ISSUE_TITLE_INVALID")
    match = TITLE_RE.fullmatch(title)
    if not match:
        raise ValueError("ISSUE_TITLE_NOT_ALLOWED")
    title_action = match.group(1)

    body = issue.get("body")
    if not isinstance(body, str) or len(body.encode("utf-8")) > 4096:
        raise ValueError("REQUEST_BODY_INVALID")
    try:
        request = json.loads(body)
    except json.JSONDecodeError as exc:
        raise ValueError("REQUEST_JSON_INVALID") from exc
    if not isinstance(request, dict) or set(request) != REQUIRED_FIELDS:
        raise ValueError("REQUEST_FIELDS_INVALID")
    if request.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("REQUEST_SCHEMA_UNSUPPORTED")

    action = request.get("action")
    if not isinstance(action, str) or action not in ALLOWED_ACTIONS or action != title_action:
        raise ValueError("ACTION_NOT_ALLOWED")
    request_id = request.get("request_id")
    if not isinstance(request_id, str):
        raise ValueError("REQUEST_ID_INVALID")
    try:
        request_id = str(uuid.UUID(request_id))
    except (ValueError, AttributeError) as exc:
        raise ValueError("REQUEST_ID_INVALID") from exc

    issued_at = parse_timestamp(request.get("issued_at"))
    expires_at = parse_timestamp(request.get("expires_at"))
    now_utc = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    if expires_at <= now_utc:
        raise ValueError("REQUEST_EXPIRED")
    if issued_at > now_utc + timedelta(seconds=120):
        raise ValueError("REQUEST_ISSUED_IN_FUTURE")
    if expires_at <= issued_at or expires_at - issued_at > timedelta(minutes=10):
        raise ValueError("REQUEST_LIFETIME_INVALID")

    issue_number = issue.get("number")
    if not isinstance(issue_number, int) or issue_number <= 0:
        raise ValueError("ISSUE_NUMBER_INVALID")
    issue_url = issue.get("html_url")
    if not isinstance(issue_url, str) or not issue_url.startswith("https://github.com/"):
        raise ValueError("ISSUE_URL_INVALID")
    return {
        "valid": True,
        "request_id": request_id,
        "action": action,
        "issue_number": issue_number,
        "issue_url": issue_url,
        "expires_at": expires_at.isoformat().replace("+00:00", "Z"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--event-file", required=True, type=Path)
    parser.add_argument("--output-file", required=True, type=Path)
    args = parser.parse_args()
    try:
        event = json.loads(args.event_file.read_text(encoding="utf-8"))
        result = validate_event(event)
        args.output_file.write_text(
            json.dumps(result, sort_keys=True) + "\n", encoding="utf-8"
        )
        print(f"CHATOPS_REQUEST: ACCEPTED {result['action']} {result['request_id']}")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        code = str(exc) if str(exc).isupper() else "REQUEST_INVALID"
        result = {"valid": False, "reason_code": code}
        args.output_file.write_text(
            json.dumps(result, sort_keys=True) + "\n", encoding="utf-8"
        )
        print(f"CHATOPS_REQUEST: REJECTED {code}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
