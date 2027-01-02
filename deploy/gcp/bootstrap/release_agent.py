#!/usr/bin/env python3
"""Pull-based, fail-closed deployment agent for the safe-idle VPS."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time
from typing import Any

SCHEMA_VERSION = "studious-pancake.release.v1"
SHA256_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
COMMIT_RE = re.compile(r"^[0-9a-f]{40}$")
RELEASE_ID_RE = re.compile(r"^[A-Za-z0-9._-]{1,120}$")


class AgentError(RuntimeError):
    """Stable deployment-agent failure."""


def run(
    command: list[str],
    *,
    check: bool = True,
    timeout: int = 120,
) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        command,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )
    if check and result.returncode != 0:
        raise AgentError(f"COMMAND_FAILED:{Path(command[0]).name}:{result.returncode}")
    return result


def required_env(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise AgentError(f"MISSING_ENV:{name}")
    return value


def expected_image_prefix(project_id: str, region: str, repository: str) -> str:
    return f"{region}-docker.pkg.dev/{project_id}/{repository}/runtime@"


def validate_manifest(
    raw: object,
    *,
    project_id: str,
    region: str,
    repository: str,
) -> dict[str, str]:
    if not isinstance(raw, dict):
        raise AgentError("MANIFEST_NOT_OBJECT")
    required = {
        "schema_version",
        "release_id",
        "source_sha",
        "image_uri",
        "created_at",
    }
    if set(raw) != required:
        raise AgentError("MANIFEST_FIELDS_INVALID")
    if raw["schema_version"] != SCHEMA_VERSION:
        raise AgentError("MANIFEST_SCHEMA_UNSUPPORTED")

    release_id = raw["release_id"]
    source_sha = raw["source_sha"]
    image_uri = raw["image_uri"]
    created_at = raw["created_at"]
    if not isinstance(release_id, str) or not RELEASE_ID_RE.fullmatch(release_id):
        raise AgentError("RELEASE_ID_INVALID")
    if not isinstance(source_sha, str) or not COMMIT_RE.fullmatch(source_sha):
        raise AgentError("SOURCE_SHA_INVALID")
    if not isinstance(image_uri, str):
        raise AgentError("IMAGE_URI_INVALID")
    prefix = expected_image_prefix(project_id, region, repository)
    if not image_uri.startswith(prefix):
        raise AgentError("IMAGE_URI_NOT_APPROVED")
    digest = image_uri[len(prefix):]
    if not SHA256_RE.fullmatch(digest):
        raise AgentError("IMAGE_URI_NOT_APPROVED")
    if not isinstance(created_at, str):
        raise AgentError("CREATED_AT_INVALID")
    try:
        timestamp = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
    except ValueError as exc:
        raise AgentError("CREATED_AT_INVALID") from exc
    if timestamp.tzinfo is None:
        raise AgentError("CREATED_AT_MUST_BE_UTC_AWARE")
    age_seconds = (datetime.now(timezone.utc) - timestamp.astimezone(timezone.utc)).total_seconds()
    if age_seconds < -300 or age_seconds > 14 * 24 * 60 * 60:
        raise AgentError("RELEASE_EXPIRED_OR_FUTURE")
    return {
        "release_id": release_id,
        "source_sha": source_sha,
        "image_uri": image_uri,
        "created_at": created_at,
    }


def _urls_from_listing(output: str) -> list[str]:
    try:
        payload = json.loads(output)
    except json.JSONDecodeError:
        payload = None
    urls: list[str] = []
    if isinstance(payload, list):
        for item in payload:
            if isinstance(item, str) and item.startswith("gs://"):
                urls.append(item)
            elif isinstance(item, dict):
                candidate = item.get("url") or item.get("name")
                if isinstance(candidate, str):
                    urls.append(candidate if candidate.startswith("gs://") else f"gs://{candidate}")
    if not urls:
        urls = [
            line.strip()
            for line in output.splitlines()
            if line.strip().startswith("gs://")
        ]
    return sorted(set(urls))


def latest_release_uri(bucket: str) -> str | None:
    listing = run(
        ["gcloud", "storage", "ls", "--format=json", f"gs://{bucket}/releases/"],
        check=False,
        timeout=45,
    )
    if listing.returncode != 0:
        raise AgentError("RELEASE_BUCKET_LIST_FAILED")
    urls = _urls_from_listing(listing.stdout)
    return urls[-1] if urls else None


def read_manifest(uri: str) -> dict[str, Any]:
    result = run(["gcloud", "storage", "cat", uri], timeout=30)
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise AgentError("MANIFEST_JSON_INVALID") from exc
    if not isinstance(payload, dict):
        raise AgentError("MANIFEST_JSON_INVALID")
    return payload


def runtime_capabilities_pass(image_uri: str) -> bool:
    result = run(
        [
            "docker", "run", "--rm", "--network", "none", "--read-only",
            "--cap-drop=ALL", "--security-opt", "no-new-privileges:true",
            "--security-opt", "apparmor=flashloan-bot-runtime",
            "--security-opt", "seccomp=/etc/docker/seccomp-runtime.json",
            "-e", "PAPER_TRADING_ONLY=true",
            "-e", "LIVE_TRADING_ENABLED=false",
            "-e", "JITO_ENABLED=false",
            "-e", "KAMINO_LIQUIDATION_ENABLED=false",
            image_uri, "capabilities", "--json",
        ],
        timeout=90,
    )
    try:
        payload = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise AgentError("CAPABILITIES_JSON_INVALID") from exc
    live = payload.get("runtime_modes", {}).get("live", {})
    if not isinstance(live, dict) or live.get("available") is not False:
        raise AgentError("LIVE_CAPABILITY_NOT_HARD_DISABLED")
    return True


def container_health(container: str) -> str:
    result = run(
        ["docker", "inspect", "--format", "{{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}}", container],
        check=False,
        timeout=15,
    )
    return result.stdout.strip() if result.returncode == 0 else "missing"


def wait_healthy(container: str, timeout_seconds: int = 60) -> bool:
    deadline = time.monotonic() + timeout_seconds
    while time.monotonic() < deadline:
        status = container_health(container)
        if status == "healthy":
            return True
        if status == "unhealthy":
            return False
        time.sleep(3)
    return False


def start_container(image_uri: str) -> None:
    run(["docker", "run", "-d", "--name", "flashloan-bot", "--restart", "unless-stopped",
         "--init", "--stop-timeout", "30",
         "--network", "none", "--user", "10001:10001", "--read-only", "--cap-drop=ALL",
         "--security-opt", "no-new-privileges:true",
         "--security-opt", "apparmor=flashloan-bot-runtime",
         "--security-opt", "seccomp=/etc/docker/seccomp-runtime.json",
         "--pids-limit", "256", "--memory", "768m", "--cpus", "1.0",
         "--ulimit", "nofile=1024:4096", "--ulimit", "nproc=256",
         "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=64m,mode=1777",
         "--tmpfs", "/run/flashloan-bot:rw,noexec,nosuid,nodev,size=16m,uid=10001,gid=10001,mode=0750",
         "--mount", "type=bind,src=/var/lib/flashloan-bot,dst=/var/lib/flashloan-bot",
         "--mount", "type=bind,src=/var/log/flashloan-bot,dst=/var/log/flashloan-bot",
         "-e", "PAPER_TRADING_ONLY=true", "-e", "LIVE_TRADING_ENABLED=false",
         "-e", "JITO_ENABLED=false", "-e", "KAMINO_LIQUIDATION_ENABLED=false",
         "-e", "FLASHLOAN_RUNTIME_STATE_PATH=/run/flashloan-bot/runtime.json",
         "-e", "FLASHLOAN_HEALTH_HOST=127.0.0.1", "-e", "FLASHLOAN_HEALTH_PORT=8080",
         "-e", "FLASHLOAN_HEALTH_URL=http://127.0.0.1:8080/health",
         image_uri, "container"], timeout=180)


def deploy(image_uri: str, state_file: Path) -> str:
    previous = state_file.read_text(encoding="utf-8").strip() if state_file.exists() else ""
    existing = run(["docker", "inspect", "flashloan-bot"], check=False, timeout=15)
    had_container = existing.returncode == 0
    if had_container:
        run(["docker", "stop", "flashloan-bot"], check=False, timeout=30)
        run(["docker", "rename", "flashloan-bot", "flashloan-bot-rollback"], timeout=15)

    try:
        start_container(image_uri)
        if not wait_healthy("flashloan-bot"):
            raise AgentError("NEW_CONTAINER_HEALTHCHECK_FAILED")
        state_file.parent.mkdir(parents=True, exist_ok=True)
        state_file.write_text(image_uri + "\n", encoding="utf-8")
        state_file.chmod(0o600)
        if had_container:
            run(["docker", "rm", "-f", "flashloan-bot-rollback"], check=False, timeout=20)
        return "DEPLOYED"
    except Exception:
        run(["docker", "rm", "-f", "flashloan-bot"], check=False, timeout=20)
        if had_container:
            run(["docker", "rename", "flashloan-bot-rollback", "flashloan-bot"], check=False, timeout=15)
            run(["docker", "start", "flashloan-bot"], check=False, timeout=30)
        elif previous:
            # First-install recovery: use the last known digest only if its
            # immutable image is still present locally.
            image = run(["docker", "image", "inspect", previous], check=False, timeout=15)
            if image.returncode == 0:
                start_container(previous)
                wait_healthy("flashloan-bot")
        raise


def publish_status(
    bucket: str,
    *,
    release_id: str,
    image_uri: str,
    container_state: str,
    last_error: str | None,
) -> None:
    now = datetime.now(timezone.utc)
    payload = {
        "schema_version": "studious-pancake.vps-status.v1",
        "observed_at": now.isoformat().replace("+00:00", "Z"),
        "release_id": release_id,
        "image_uri": image_uri,
        "container_state": container_state,
        "live_enabled": False,
        "signer_reachable": False,
        "sender_reachable": False,
        "transactions_sent": 0,
        "last_error_code": last_error,
    }
    out = Path("/var/lib/studious-pancake-release-agent/status.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, sort_keys=True) + "\n", encoding="utf-8")
    out.chmod(0o600)
    key = now.strftime("%Y%m%dT%H%M%SZ") + "-vps.json"
    run(["gcloud", "storage", "cp", str(out), f"gs://{bucket}/status/{key}"],
        check=False, timeout=45)


def once() -> int:
    project_id = required_env("GCP_PROJECT_ID")
    region = required_env("GCP_REGION")
    repository = required_env("GCP_ARTIFACT_REPOSITORY")
    bucket = required_env("GCP_RELEASE_BUCKET")
    status_bucket = required_env("GCP_STATUS_BUCKET")
    state_file = Path("/var/lib/studious-pancake-release-agent/current-image")
    current_image = state_file.read_text(encoding="utf-8").strip() if state_file.exists() else ""
    release_id = "none"
    last_error: str | None = None

    try:
        uri = latest_release_uri(bucket)
        if uri:
            raw = read_manifest(uri)
            manifest = validate_manifest(raw, project_id=project_id, region=region, repository=repository)
            release_id = manifest["release_id"]
            image_uri = manifest["image_uri"]
            if image_uri != current_image:
                runtime_capabilities_pass(image_uri)
                run(["gcloud", "auth", "configure-docker", f"{region}-docker.pkg.dev", "--quiet"],
                    timeout=45)
                run(["docker", "pull", image_uri], timeout=300)
                deploy(image_uri, state_file)
                current_image = image_uri
        container = container_health("flashloan-bot")
        publish_status(status_bucket, release_id=release_id, image_uri=current_image,
                       container_state=container, last_error=None)
        return 0
    except AgentError as exc:
        last_error = str(exc).split(":", 1)[0]
        publish_status(status_bucket, release_id=release_id, image_uri=current_image,
                       container_state=container_health("flashloan-bot"), last_error=last_error)
        print(last_error, file=sys.stderr)
        return 1


def main() -> int:
    argparse.ArgumentParser(description=__doc__).parse_args()
    return once()


if __name__ == "__main__":
    raise SystemExit(main())
