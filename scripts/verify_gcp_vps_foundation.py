#!/usr/bin/env python3
"""Static safety-contract verifier for the GCP VPS bootstrap slice."""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
TERRAFORM = ROOT / "deploy" / "gcp" / "terraform"
BOOTSTRAP = ROOT / "deploy" / "gcp" / "bootstrap"


def main() -> int:
    main_tf = (TERRAFORM / "main.tf").read_text(encoding="utf-8")
    startup = (BOOTSTRAP / "startup.sh").read_text(encoding="utf-8")
    agent = (BOOTSTRAP / "release_agent.py").read_text(encoding="utf-8")
    policy = json.loads(
        (ROOT / "deploy" / "production" / "container_sandbox_policy.json").read_text(encoding="utf-8")
    )

    checks = {
        "private VM has no public IP": re.search(r"^\s*access_config\s*\{", main_tf, re.MULTILINE) is None,
        "IAP SSH source is narrow": "35.235.240.0/20" in main_tf,
        "OS Login enabled": re.search(r'"enable-oslogin"\s*=\s*"TRUE"', main_tf) is not None,
        "dedicated runtime service account": "studious-vps-runtime" in main_tf,
        "private release bucket": re.search(r'public_access_prevention\s*=\s*"enforced"', main_tf) is not None,
        "separate deploy/chatops identities": (
            "studious-gha-publisher" in main_tf and "studious-gha-chatops" in main_tf
        ),
        "release and status buckets are distinct": (
            "google_storage_bucket.releases.name" in main_tf
            and "google_storage_bucket.status.name" in main_tf
        ),
        "issuer condition pins exact workflows": (
            "gcp-build-deploy.yml@refs/heads/main" in main_tf
            and "gcp-chatops.yml@refs/heads/main" in main_tf
        ),
        "container stays network-isolated": '"--network", "none"' in agent,
        "container uses existing AppArmor profile": "apparmor=flashloan-bot-runtime" in agent and "apparmor-profile" in main_tf,
        "container uses existing seccomp profile": "seccomp=/etc/docker/seccomp-runtime.json" in agent and "seccomp-profile" in main_tf,
        "live is hard-disabled": "LIVE_TRADING_ENABLED=false" in agent,
        "sender-free deployment": "transactions_sent" in agent and "signer_reachable" in agent,
        "sandbox manifest already requires no-new-privileges": (
            policy["linux_security"]["no_new_privileges"] is True
        ),
        "bootstrap has no secret/key input": not re.search(
            r"(PRIVATE_KEY|SEED_PHRASE|SECRET_KEY|SSH_PRIVATE_KEY)", startup + main_tf
        ),
    }
    failed = [name for name, passed in checks.items() if not passed]
    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'} {name}")
    if failed:
        print("GCP_VPS_FOUNDATION: FAIL", file=sys.stderr)
        return 1
    print("GCP_VPS_FOUNDATION: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
