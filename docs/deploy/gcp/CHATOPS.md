# ChatGPT-to-VPS ChatOps MVP

Wave A uses a GitHub Issue as a small typed command envelope. The workflow never treats issue text as shell input.

## Supported commands

Create an issue with one of these exact titles:

- [OPS] CHECK_REPO
- [OPS] GET_VPS_STATUS

The issue body must be raw JSON (not a Markdown code fence):

{
  "schema_version": "krypton.chatops-command.v1",
  "request_id": "550e8400-e29b-41d4-a716-446655440000",
  "action": "GET_VPS_STATUS",
  "issued_at": "2027-01-02T00:00:00Z",
  "expires_at": "2027-01-02T00:05:00Z"
}

The example timestamps are illustrative; every request must use a fresh UTC issue time and expiry no more than ten minutes later.

## Authorization

- The workflow accepts only issues authored by the configured immutable GitHub owner ID.
- The title must match the allowlisted action and the JSON action must match the title.
- The schema rejects unknown fields, arbitrary command strings, stale requests, invalid UUIDs and bodies over 4 KiB.
- Google OIDC trust is restricted to the exact ChatOps workflow, repository ID, owner ID and issues event.
- The ChatOps service account has GCS object read only. It cannot publish releases, access the VM, change IAM, or access signing/trading capabilities.

## Results

CHECK_REPO reads the exact workflow commit, installs the pinned Python runtime and returns CLI status/capability evidence.

GET_VPS_STATUS reads the newest GCS heartbeat and passes it through a strict redaction/validation allowlist. It rejects any status that claims live enabled, signer/sender reachable or non-zero submitted transactions.

The workflow posts a comment to the issue. GitHub Issues and their comments in this repository are public; do not put secrets, private RPC URLs, wallet identifiers or confidential market information in an issue body or comment. The status payload deliberately contains only release identity, health and safe capability flags.

## Deliberate exclusions

No arbitrary shell, SSH, workflow_dispatch from issue text, deployment, paper execution, wallet, signing, borrowing, transaction submission, balance movement, or live trading command is available in this MVP. A future release workflow still requires the separate gcp-staging environment approval.
