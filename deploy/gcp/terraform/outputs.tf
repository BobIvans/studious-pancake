output "project_id" {
  value       = var.project_id
  description = "Google Cloud project ID."
}

output "region" {
  value       = var.region
  description = "Deployment region."
}

output "vm_name" {
  value       = google_compute_instance.runtime.name
  description = "Private Compute Engine VM name."
}

output "vm_zone" {
  value       = google_compute_instance.runtime.zone
  description = "Compute Engine zone."
}

output "artifact_repository" {
  value       = google_artifact_registry_repository.runtime.repository_id
  description = "Artifact Registry repository ID."
}

output "release_bucket" {
  value       = google_storage_bucket.releases.name
  description = "Private release manifest and status bucket."
}

output "deploy_workload_identity_provider" {
  value       = google_iam_workload_identity_pool_provider.github_deploy.name
  description = "Set as the GCP_DEPLOY_WIF_PROVIDER GitHub Actions variable."
}

output "deploy_service_account" {
  value       = google_service_account.github_deploy.email
  description = "Set as the GCP_DEPLOY_SERVICE_ACCOUNT GitHub Actions variable."
}

output "chatops_workload_identity_provider" {
  value       = google_iam_workload_identity_pool_provider.github_chatops.name
  description = "Set as the GCP_CHATOPS_WIF_PROVIDER GitHub Actions variable."
}

output "chatops_service_account" {
  value       = google_service_account.github_chatops.email
  description = "Set as the GCP_CHATOPS_SERVICE_ACCOUNT GitHub Actions variable."
}

output "status_bucket" {
  value       = google_storage_bucket.status.name
  description = "Separate private bucket for sanitized VPS status heartbeats."
}
