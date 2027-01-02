#!/usr/bin/env bash
set -euo pipefail

META="http://metadata.google.internal/computeMetadata/v1/instance/attributes"
meta() {
  curl --fail --silent --show-error --retry 5 --retry-connrefused \
    -H "Metadata-Flavor: Google" "${META}/$1"
}

PROJECT_ID="$(meta project-id)"
REGION="$(meta region)"
REPOSITORY="$(meta artifact-repository)"
RELEASE_BUCKET="$(meta release-bucket)"
STATUS_BUCKET="$(meta status-bucket)"
APPARMOR_PROFILE="$(meta apparmor-profile)"
SECCOMP_PROFILE="$(meta seccomp-profile)"

export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y --no-install-recommends ca-certificates curl gnupg docker.io apparmor apparmor-utils python3

install -d -m 0755 /etc/apt/keyrings
curl --fail --silent --show-error https://packages.cloud.google.com/apt/doc/apt-key.gpg \
  | gpg --dearmor --yes -o /etc/apt/keyrings/cloud.google.gpg
chmod 0644 /etc/apt/keyrings/cloud.google.gpg
printf '%s\n' \
  "deb [signed-by=/etc/apt/keyrings/cloud.google.gpg] https://packages.cloud.google.com/apt cloud-sdk main" \
  > /etc/apt/sources.list.d/google-cloud-sdk.list
apt-get update
apt-get install -y --no-install-recommends google-cloud-cli
apt-get clean
rm -rf /var/lib/apt/lists/*

systemctl enable --now apparmor
install -d -m 0755 /etc/apparmor.d /etc/docker
printf '%s\n' "$APPARMOR_PROFILE" > /etc/apparmor.d/flashloan-bot-runtime
printf '%s\n' "$SECCOMP_PROFILE" > /etc/docker/seccomp-runtime.json
chmod 0644 /etc/apparmor.d/flashloan-bot-runtime /etc/docker/seccomp-runtime.json
apparmor_parser -r -W /etc/apparmor.d/flashloan-bot-runtime
systemctl enable --now docker
gcloud auth configure-docker "${REGION}-docker.pkg.dev" --quiet

install -d -m 0750 /var/lib/studious-pancake-release-agent
install -d -o 10001 -g 10001 -m 0750 /var/lib/flashloan-bot /var/log/flashloan-bot
curl --fail --silent --show-error \
  -H "Metadata-Flavor: Google" \
  "${META}/release-agent-script" \
  -o /usr/local/lib/studious-pancake-release-agent.py
chmod 0750 /usr/local/lib/studious-pancake-release-agent.py

cat > /etc/default/studious-pancake-release-agent <<EOF
GCP_PROJECT_ID=${PROJECT_ID}
GCP_REGION=${REGION}
GCP_ARTIFACT_REPOSITORY=${REPOSITORY}
GCP_RELEASE_BUCKET=${RELEASE_BUCKET}
GCP_STATUS_BUCKET=${STATUS_BUCKET}
EOF
chmod 0640 /etc/default/studious-pancake-release-agent

cat > /etc/systemd/system/studious-pancake-release-agent.service <<'EOF'
[Unit]
Description=Studious Pancake digest-pinned release poller
After=network-online.target docker.service
Wants=network-online.target
Requires=docker.service

[Service]
Type=oneshot
User=root
EnvironmentFile=/etc/default/studious-pancake-release-agent
ExecStart=/usr/bin/python3 /usr/local/lib/studious-pancake-release-agent.py --once
NoNewPrivileges=true
PrivateTmp=true
ProtectHome=true
ProtectSystem=full
ProtectKernelTunables=true
ProtectControlGroups=true
ProtectKernelModules=true
ReadWritePaths=/var/lib/docker /var/lib/flashloan-bot /var/lib/studious-pancake-release-agent /var/log/flashloan-bot /run/docker.sock
RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6
LockPersonality=true
UMask=0077

[Install]
WantedBy=multi-user.target
EOF

cat > /etc/systemd/system/studious-pancake-release-agent.timer <<'EOF'
[Unit]
Description=Poll approved Studious Pancake releases

[Timer]
OnBootSec=45s
OnUnitActiveSec=60s
RandomizedDelaySec=10s
Persistent=true
Unit=studious-pancake-release-agent.service

[Install]
WantedBy=timers.target
EOF

systemctl daemon-reload
systemctl enable --now studious-pancake-release-agent.timer
