#!/usr/bin/env python3
"""Validate and redact the VPS status heartbeat before returning it to ChatGPT."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
from typing import Any

SHA_IMAGE_RE = re.compile(
    r"^[a-z0-9.-]+-docker\.pkg\.dev/[a-z0-9-]+/[a-z0-9-]+/runtime@sha256:[0-9a-f]{64}$"
)


def sanitize_status(payload: object) -> dict[str, Any]:
    if not isinstance(payload, dict):
        raise ValueError("VPS_STATUS_NOT_OBJECT")
    if payload.get("schema_version") != "studious-pancake.vps-status.v1":
        raise ValueError("VPS_STATUS_SCHEMA_UNSUPPORTED")
    image_uri = payload.get("image_uri", "")
    if image_uri and (not isinstance(image_uri, str) or not SHA_IMAGE_RE.fullmatch(image_uri)):
        raise ValueError("VPS_STATUS_IMAGE_INVALID")
    if payload.get("live_enabled") is not False:
        raise ValueError("VPS_LIVE_FLAG_NOT_CLOSED")
    if payload.get("signer_reachable") is not False or payload.get("sender_reachable") is not False:
        raise ValueError("VPS_SIGNER_OR_SENDER_REACHABLE")
    if payload.get("transactions_sent") != 0:
        raise ValueError("VPS_TRANSACTION_COUNT_NOT_ZERO")
    state = payload.get("container_state")
    if state not in {"healthy", "starting", "unhealthy", "missing", "none"}:
        raise ValueError("VPS_CONTAINER_STATE_INVALID")
    for key in ("observed_at", "release_id"):
        if not isinstance(payload.get(key), str):
            raise ValueError(f"VPS_STATUS_{key.upper()}_INVALID")
    error = payload.get("last_error_code")
    if error is not None and (not isinstance(error, str) or len(error) > 80):
        raise ValueError("VPS_STATUS_ERROR_CODE_INVALID")
    return {
        "schema_version": payload["schema_version"],
        "observed_at": payload["observed_at"],
        "release_id": payload["release_id"],
        "image_uri": image_uri,
        "container_state": state,
        "live_enabled": False,
        "signer_reachable": False,
        "sender_reachable": False,
        "transactions_sent": 0,
        "last_error_code": error,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(sanitize_status(payload), sort_keys=True))
        return 0
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        code = str(exc) if str(exc).isupper() else "VPS_STATUS_INVALID"
        print(json.dumps({"valid": False, "reason_code": code}, sort_keys=True))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
