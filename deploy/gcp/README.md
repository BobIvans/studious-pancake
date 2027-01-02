# Google Cloud VPS foundation

This is the Wave A infrastructure foundation for the Studious Pancake safe-idle runtime.

## Safety and cost boundary

- Terraform describes resources only. Nothing is provisioned by CI.
- Review `terraform plan` and the Google Cloud billing estimate before running `terraform apply`.
- The VM has **no public IP**. Operator SSH, when needed, is through IAP TCP forwarding and OS Login.
- GitHub Actions receives no SSH key and no Compute Engine admin role. It can publish an immutable image and a release manifest only.
- The VM-side release agent polls the private bucket, validates a strict manifest and starts the image in Docker `network=none`.
- The container's defaults remain safe-idle: `PAPER_TRADING_ONLY=true`, `LIVE_TRADING_ENABLED=false`, `JITO_ENABLED=false`.
- No wallet, signer, RPC credential, transaction sender or trading command is installed or enabled by this foundation.

Cloud NAT is enabled by default so Debian can install the host packages and the VM can reach Google APIs. This has a recurring cost. Set `enable_cloud_nat=false` only when using a prebuilt image and a separately verified private egress path. The current container has no network regardless of host NAT.

## Prerequisites

1. A Google Cloud project with billing enabled and permission to enable APIs, create Compute Engine/network/IAM/Artifact Registry/Storage resources, and attach the runtime service account.
2. Terraform CLI 1.17.3.
3. The Google provider is pinned to 8.12.0 in `versions.tf`.
4. The GitHub repository ID and owner ID must match the immutable IDs in GitHub. Defaults point to `BobIvans/studious-pancake`; override only if this is a deliberate fork.

## First use

```bash
cd deploy/gcp/terraform
cp terraform.tfvars.example terraform.tfvars
# Edit project_id and verify the region/zone and bucket name.
terraform init
terraform fmt -check -recursive
terraform validate
terraform plan -out=tfplan
terraform show tfplan
# Apply only after reviewing the plan and project billing.
terraform apply tfplan
```

Do not commit `terraform.tfvars`, state files, plan files or credentials. Terraform state contains resource metadata and must be kept private. For a shared team deployment, configure a pre-existing, private GCS backend bucket before the first apply; this module deliberately does not pretend that a bucket created in the same apply can already hold that apply's initial state.

## GitHub repository variables

After Terraform apply, configure these non-secret Actions variables from Terraform outputs:

- `GCP_PROJECT_ID`
- `GCP_REGION`
- `GCP_ARTIFACT_REPOSITORY`
- `GCP_RELEASE_BUCKET`
- `GCP_STATUS_BUCKET`
- `GCP_DEPLOY_WIF_PROVIDER`
- `GCP_DEPLOY_SERVICE_ACCOUNT`
- `GCP_CHATOPS_WIF_PROVIDER`
- `GCP_CHATOPS_SERVICE_ACCOUNT`

Create a protected GitHub Environment named `gcp-staging` and require a human reviewer. The publish workflow has no deploy authority until that environment is approved.

## What gets created

- Dedicated VPC and subnet with Private Google Access.
- Cloud Router/NAT (optional, enabled by default).
- Firewall allowing SSH only from the Google IAP TCP forwarding range.
- One Debian 12 E2-medium VM with no external IP, OS Login and Shielded VM settings.
- Docker, Google Cloud CLI and a systemd pull-based release agent.
- Docker Artifact Registry repository and a separate private GCS release-manifest and status-heartbeat buckets.
- Separate runtime, GitHub publisher and read-only ChatOps service accounts.
- Separate GitHub OIDC Workload Identity Federation pools/providers for the release workflow and the issue-triggered read-only ChatOps workflow.

## Operator access

Grant the human operator `roles/iap.tunnelResourceAccessor`, `roles/compute.osLogin` and `roles/compute.viewer` as appropriate. Use IAP, for example:

```bash
gcloud compute ssh studious-pancake-vps \
  --project="$GCP_PROJECT_ID" \
  --zone="$GCP_ZONE" \
  --tunnel-through-iap
```

Do not grant the GitHub publisher service account OS Login, OS Admin Login, Compute Admin or SSH permissions.

## Release flow

The release workflow builds and smoke-tests the existing Dockerfile, pushes an immutable SHA-tagged image to Artifact Registry, resolves the registry digest, and writes a uniquely named JSON manifest to the private GCS `releases/` prefix. The VM agent consumes the newest manifest and verifies:

- exact schema and field set;
- expected project/region/repository image prefix;
- immutable `@sha256:` digest;
- 40-character source commit SHA;
- bounded release timestamp.

The agent smoke-tests `flashloan-bot status` and `flashloan-bot capabilities`, requires live mode to remain unavailable, then starts the container with no network. A failed health check rolls back to the previous image. The agent publishes a secret-free status snapshot under `status/` for ChatOps readback.

The VM agent is a deployment controller, not a trading agent. It has no signer interface and never submits transactions.
