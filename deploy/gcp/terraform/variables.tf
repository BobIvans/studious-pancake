variable "project_id" {
  description = "Existing Google Cloud project ID. Billing must already be enabled."
  type        = string

  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{4,28}[a-z0-9]$", var.project_id))
    error_message = "project_id must be a valid Google Cloud project ID."
  }
}

variable "region" {
  description = "European deployment region."
  type        = string
  default     = "europe-west4"
}

variable "zone" {
  description = "Compute Engine zone in region."
  type        = string
  default     = "europe-west4-a"
}

variable "machine_type" {
  description = "Initial low-cost shared-core VM shape."
  type        = string
  default     = "e2-medium"
}

variable "boot_disk_size_gb" {
  description = "Persistent boot disk size."
  type        = number
  default     = 30
}

variable "enable_cloud_nat" {
  description = "Cloud NAT is required for Debian package bootstrap and host-side Google API access when the VM has no public IP. It incurs recurring charges."
  type        = bool
  default     = true
}

variable "release_bucket_name" {
  description = "Optional globally unique GCS bucket name. Empty uses <project_id>-studious-releases."
  type        = string
  default     = ""
}

variable "github_repository" {
  description = "Exact GitHub owner/repository claim."
  type        = string
  default     = "BobIvans/studious-pancake"
}

variable "github_repository_id" {
  description = "Immutable GitHub repository ID claim."
  type        = string
  default     = "1299975158"
}

variable "github_owner_id" {
  description = "Immutable GitHub owner ID claim."
  type        = string
  default     = "130351128"
}

variable "labels" {
  description = "Labels attached to billable resources."
  type        = map(string)
  default = {
    application = "studious-pancake"
    environment = "staging"
    managed_by  = "terraform"
  }
}

variable "status_bucket_name" {
  description = "Optional globally unique GCS bucket name for sanitized VM heartbeat only."
  type        = string
  default     = ""
}
