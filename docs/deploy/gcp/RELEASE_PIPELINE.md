# GCP staging release workflow

The `gcp-build-deploy.yml` workflow uses a pull-based release handoff. GitHub Actions never opens SSH to the VPS and never receives Compute Engine, OS Login, IAP, signer or sender permissions.

## Workflow modes

- Pull requests: build the existing Dockerfile and smoke-test `flashloan-bot status` and `capabilities` in Docker `network=none`.
- `workflow_dispatch` + `DRY_RUN`: run the same image build/smoke without GCP credentials.
- `workflow_dispatch` + `PUBLISH_STAGING`: requires the `gcp-staging` protected GitHub Environment, obtains a short-lived OIDC identity, pushes the image to Artifact Registry and writes one uniquely named digest-pinned release manifest to the private GCS bucket.

The VM polls the bucket every 60 seconds. It validates the exact manifest schema, image repository prefix, SHA-256 digest, source commit and expiry before pulling the image. New images start with `network=none`, non-root UID 10001, read-only root filesystem, dropped capabilities, no-new-privileges and strict resource limits. A failed Docker health check restores the previous container.

## Required GitHub setup

After applying the reviewed Terraform configuration, create repository Actions variables (not secrets):

- `GCP_PROJECT_ID`
- `GCP_REGION`
- `GCP_ARTIFACT_REPOSITORY`
- `GCP_RELEASE_BUCKET`
- `GCP_DEPLOY_WIF_PROVIDER`
- `GCP_DEPLOY_SERVICE_ACCOUNT`

Create GitHub Environment `gcp-staging` and configure required reviewers before using `PUBLISH_STAGING`. Protect `main`; the Google Workload Identity Federation provider additionally requires the exact repository ID, owner ID, workflow path, main ref and `workflow_dispatch` event.

## Permissions

The GitHub publisher service account has only:

- `roles/artifactregistry.writer` on the single runtime repository;
- `roles/storage.objectCreator` on the release bucket.

It has no Compute Engine roles, no OS Login, no IAP access and no service-account key. The VM service account has Artifact Registry read, release manifest read and status object create. The ChatOps reader has GCS object read only.

## Rollback

A rollback is another protected release publication referencing a previously qualified immutable image digest. The VM agent also retains the previous healthy container and restores it automatically if a candidate fails health checks. Do not overwrite or retag an existing digest.
