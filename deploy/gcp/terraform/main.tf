locals {
  required_services = toset([
    "artifactregistry.googleapis.com",
    "cloudresourcemanager.googleapis.com",
    "compute.googleapis.com",
    "iam.googleapis.com",
    "iamcredentials.googleapis.com",
    "iap.googleapis.com",
    "serviceusage.googleapis.com",
    "storage.googleapis.com",
    "sts.googleapis.com",
  ])

  release_bucket_name = var.release_bucket_name != "" ? var.release_bucket_name : "${var.project_id}-studious-releases"
  status_bucket_name  = var.status_bucket_name != "" ? var.status_bucket_name : "${var.project_id}-studious-status"
  artifact_repository = "studious-pancake"
  vm_name             = "studious-pancake-vps"
}

data "google_project" "current" {
  project_id = var.project_id
}

resource "google_project_service" "required" {
  for_each = local.required_services

  project            = var.project_id
  service            = each.value
  disable_on_destroy = false
}

resource "google_compute_network" "runtime" {
  name                    = "studious-pancake-vpc"
  auto_create_subnetworks = false
  routing_mode            = "REGIONAL"
  depends_on              = [google_project_service.required]
}

resource "google_compute_subnetwork" "runtime" {
  name                     = "studious-pancake-subnet"
  region                   = var.region
  network                  = google_compute_network.runtime.id
  ip_cidr_range            = "10.42.0.0/24"
  private_ip_google_access = true
  stack_type               = "IPV4_ONLY"
}

resource "google_compute_router" "runtime" {
  count   = var.enable_cloud_nat ? 1 : 0
  name    = "studious-pancake-router"
  region  = var.region
  network = google_compute_network.runtime.id
}

resource "google_compute_router_nat" "runtime" {
  count                              = var.enable_cloud_nat ? 1 : 0
  name                               = "studious-pancake-nat"
  router                             = google_compute_router.runtime[0].name
  region                             = var.region
  nat_ip_allocate_option             = "AUTO_ONLY"
  source_subnetwork_ip_ranges_to_nat = "LIST_OF_SUBNETWORKS"
  enable_dynamic_port_allocation     = true
  min_ports_per_vm                   = 64
  max_ports_per_vm                   = 4096

  subnetwork {
    name                    = google_compute_subnetwork.runtime.id
    source_ip_ranges_to_nat = ["ALL_IP_RANGES"]
  }
}

resource "google_compute_firewall" "iap_ssh" {
  name      = "studious-pancake-iap-ssh"
  network   = google_compute_network.runtime.name
  direction = "INGRESS"
  priority  = 1000

  source_ranges = ["35.235.240.0/20"]
  target_tags   = ["studious-pancake-vps"]

  allow {
    protocol = "tcp"
    ports    = ["22"]
  }
}

resource "google_artifact_registry_repository" "runtime" {
  location      = var.region
  repository_id = local.artifact_repository
  description   = "Digest-pinned Studious Pancake runtime images"
  format        = "DOCKER"
  labels        = var.labels

  depends_on = [google_project_service.required]
}

resource "google_storage_bucket" "releases" {
  name                        = local.release_bucket_name
  location                    = var.region
  storage_class               = "STANDARD"
  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"
  force_destroy               = false
  labels                      = var.labels

  versioning {
    enabled = true
  }

  lifecycle_rule {
    action {
      type = "Delete"
    }

    condition {
      age     = 14
      is_live = false
    }
  }

  lifecycle_rule {
    action {
      type = "Delete"
    }

    condition {
      age            = 14
      matches_prefix = ["status/"]
    }
  }

  depends_on = [google_project_service.required]
}

resource "google_storage_bucket" "status" {
  name                        = local.status_bucket_name
  location                    = var.region
  storage_class               = "STANDARD"
  uniform_bucket_level_access = true
  public_access_prevention    = "enforced"
  force_destroy               = false
  labels                      = var.labels

  lifecycle_rule {
    action {
      type = "Delete"
    }

    condition {
      age = 14
    }
  }

  depends_on = [google_project_service.required]
}

resource "google_service_account" "runtime" {
  account_id   = "studious-vps-runtime"
  display_name = "Studious Pancake VPS runtime (read release, write status)"
  depends_on   = [google_project_service.required]
}

resource "google_service_account" "github_deploy" {
  account_id   = "studious-gha-publisher"
  display_name = "GitHub Actions image publisher (no VM login)"
  depends_on   = [google_project_service.required]
}

resource "google_service_account" "github_chatops" {
  account_id   = "studious-gha-chatops"
  display_name = "GitHub Actions read-only ChatOps status reader"
  depends_on   = [google_project_service.required]
}

resource "google_artifact_registry_repository_iam_member" "runtime_reader" {
  location   = google_artifact_registry_repository.runtime.location
  repository = google_artifact_registry_repository.runtime.name
  role       = "roles/artifactregistry.reader"
  member     = "serviceAccount:${google_service_account.runtime.email}"
}

resource "google_artifact_registry_repository_iam_member" "github_writer" {
  location   = google_artifact_registry_repository.runtime.location
  repository = google_artifact_registry_repository.runtime.name
  role       = "roles/artifactregistry.writer"
  member     = "serviceAccount:${google_service_account.github_deploy.email}"
}

resource "google_storage_bucket_iam_member" "runtime_release_reader" {
  bucket = google_storage_bucket.releases.name
  role   = "roles/storage.objectViewer"
  member = "serviceAccount:${google_service_account.runtime.email}"
}

resource "google_storage_bucket_iam_member" "runtime_status_writer" {
  bucket = google_storage_bucket.status.name
  role   = "roles/storage.objectCreator"
  member = "serviceAccount:${google_service_account.runtime.email}"
}

resource "google_storage_bucket_iam_member" "github_release_writer" {
  bucket = google_storage_bucket.releases.name
  role   = "roles/storage.objectCreator"
  member = "serviceAccount:${google_service_account.github_deploy.email}"
}

resource "google_storage_bucket_iam_member" "github_status_reader" {
  bucket = google_storage_bucket.status.name
  role   = "roles/storage.objectViewer"
  member = "serviceAccount:${google_service_account.github_chatops.email}"
}

resource "google_iam_workload_identity_pool" "github_deploy" {
  workload_identity_pool_id = "studious-github-deploy"
  display_name              = "Studious Pancake release publisher"
  description               = "Only the protected main-branch GCP release workflow."
  depends_on                = [google_project_service.required]
}

resource "google_iam_workload_identity_pool_provider" "github_deploy" {
  workload_identity_pool_id          = google_iam_workload_identity_pool.github_deploy.workload_identity_pool_id
  workload_identity_pool_provider_id = "studious-main-release"
  display_name                       = "Studious main release workflow"

  attribute_mapping = {
    "google.subject"          = "assertion.sub"
    "attribute.repository_id" = "assertion.repository_id"
  }

  attribute_condition = "assertion.repository_id == '${var.github_repository_id}' && assertion.repository_owner_id == '${var.github_owner_id}' && assertion.ref == 'refs/heads/main' && assertion.workflow_ref == '${var.github_repository}/.github/workflows/gcp-build-deploy.yml@refs/heads/main' && assertion.event_name == 'workflow_dispatch'"

  oidc {
    issuer_uri = "https://token.actions.githubusercontent.com"
  }
}

resource "google_service_account_iam_member" "github_deploy_wif" {
  service_account_id = google_service_account.github_deploy.name
  role               = "roles/iam.workloadIdentityUser"
  member             = "principalSet://iam.googleapis.com/${google_iam_workload_identity_pool.github_deploy.name}/attribute.repository_id/${var.github_repository_id}"
}

resource "google_iam_workload_identity_pool" "github_chatops" {
  workload_identity_pool_id = "studious-github-chatops"
  display_name              = "Studious Pancake read-only ChatOps"
  description               = "Only owner-authored issues handled by the protected ChatOps workflow."
  depends_on                = [google_project_service.required]
}

resource "google_iam_workload_identity_pool_provider" "github_chatops" {
  workload_identity_pool_id          = google_iam_workload_identity_pool.github_chatops.workload_identity_pool_id
  workload_identity_pool_provider_id = "studious-owner-issues"
  display_name                       = "Studious owner-only issue workflow"

  attribute_mapping = {
    "google.subject"          = "assertion.sub"
    "attribute.repository_id" = "assertion.repository_id"
  }

  attribute_condition = "assertion.repository_id == '${var.github_repository_id}' && assertion.repository_owner_id == '${var.github_owner_id}' && assertion.actor_id == '${var.github_owner_id}' && assertion.ref == 'refs/heads/main' && assertion.workflow_ref == '${var.github_repository}/.github/workflows/gcp-chatops.yml@refs/heads/main' && assertion.event_name == 'issues'"

  oidc {
    issuer_uri = "https://token.actions.githubusercontent.com"
  }
}

resource "google_service_account_iam_member" "github_chatops_wif" {
  service_account_id = google_service_account.github_chatops.name
  role               = "roles/iam.workloadIdentityUser"
  member             = "principalSet://iam.googleapis.com/${google_iam_workload_identity_pool.github_chatops.name}/attribute.repository_id/${var.github_repository_id}"
}

resource "google_compute_instance" "runtime" {
  name                      = local.vm_name
  zone                      = var.zone
  machine_type              = var.machine_type
  tags                      = ["studious-pancake-vps"]
  allow_stopping_for_update = true
  deletion_protection       = true
  labels                    = var.labels

  boot_disk {
    auto_delete = true

    initialize_params {
      image = "debian-cloud/debian-12"
      size  = var.boot_disk_size_gb
      type  = "pd-balanced"
    }
  }

  network_interface {
    subnetwork = google_compute_subnetwork.runtime.id
    # Deliberately no access_config: the VM has no public IPv4 address.
  }

  service_account {
    email  = google_service_account.runtime.email
    scopes = ["cloud-platform"]
  }

  shielded_instance_config {
    enable_secure_boot          = true
    enable_vtpm                 = true
    enable_integrity_monitoring = true
  }

  metadata = {
    "enable-oslogin"         = "TRUE"
    "block-project-ssh-keys" = "TRUE"
    "project-id"             = var.project_id
    "region"                 = var.region
    "artifact-repository"    = google_artifact_registry_repository.runtime.repository_id
    "release-bucket"         = google_storage_bucket.releases.name
    "release-agent-script"   = file("${path.module}/../bootstrap/release_agent.py")
    "apparmor-profile"       = file("${path.module}/../../production/apparmor-flashloan-bot")
    "seccomp-profile"        = file("${path.module}/../../production/seccomp-runtime.json")
    "status-bucket"          = google_storage_bucket.status.name
  }

  metadata_startup_script = file("${path.module}/../bootstrap/startup.sh")

  depends_on = [
    google_compute_router_nat.runtime,
    google_compute_firewall.iap_ssh,
    google_artifact_registry_repository_iam_member.runtime_reader,
    google_storage_bucket_iam_member.runtime_release_reader,
    google_storage_bucket_iam_member.runtime_status_writer,
  ]
}
