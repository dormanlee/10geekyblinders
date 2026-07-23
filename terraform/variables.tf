# ==============================================================================
# Terraform Input Variables Definition
# Project: hack-team-10geekyblinders
# ==============================================================================

variable "project_id" {
  description = "The GCP Project ID"
  type        = string
  default     = "hack-team-10geekyblinders"
}

variable "project_number" {
  description = "The GCP Project Number"
  type        = string
  default     = "847025459958"
}

variable "region" {
  description = "Default GCP Region for compute and storage resources"
  type        = string
  default     = "us-central1"
}

variable "workload_sa_email" {
  description = "Email address of the Workload Service Account attached to compute workloads"
  type        = string
  default     = "workload@hack-team-10geekyblinders.iam.gserviceaccount.com"
}

variable "infra_sa_email" {
  description = "Email address of the Infrastructure Service Account used to deploy resources"
  type        = string
  default     = "infrastructure@hack-team-10geekyblinders.iam.gserviceaccount.com"
}

variable "infra_sa_id" {
  description = "Fully qualified ID of the Infrastructure Service Account"
  type        = string
  default     = "projects/hack-team-10geekyblinders/serviceAccounts/infrastructure@hack-team-10geekyblinders.iam.gserviceaccount.com"
}

variable "workload_sa_id" {
  description = "Fully qualified ID of the Workload Service Account"
  type        = string
  default     = "projects/hack-team-10geekyblinders/serviceAccounts/workload@hack-team-10geekyblinders.iam.gserviceaccount.com"
}

variable "workload_identity_provider" {
  description = "ID of the Workload Identity Provider for GitHub Actions"
  type        = string
  default     = "projects/662541806905/locations/global/workloadIdentityPools/github-2026/providers/github-2026"
}

variable "openshift_namespace" {
  description = "OpenShift team namespace"
  type        = string
  default     = "10geekyblinders-official"
}

variable "openshift_registry" {
  description = "OpenShift internal registry URL"
  type        = string
  default     = "image-registry.openshift-image-registry.svc:5000"
}

variable "openshift_server" {
  description = "OpenShift cluster API endpoint URL"
  type        = string
  default     = "https://api.dbhackathon.swedencentral.aroapp.io:6443"
}

variable "app_image" {
  description = "Docker image URL for the Cloud Run service"
  type        = string
  default     = "us-docker.pkg.dev/cloudrun/container/hello"
}
