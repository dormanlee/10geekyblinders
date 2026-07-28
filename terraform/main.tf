# ==============================================================================
# Google Cloud Storage (GCS) Buckets Provisioning & Lifecycle Policies
# Project: hack-team-10geekyblinders
# ==============================================================================

# 1. System Artifacts & Build Outputs Bucket
resource "google_storage_bucket" "analysis_bucket" {
  name                        = "hack-team-10geekyblinders_artifacts"
  project                     = var.project_id
  location                    = "europe-west1"
  force_destroy               = false
  public_access_prevention    = "enforced" # Security: Enforce Public Access Prevention
  uniform_bucket_level_access = true       # Security: Enforce Uniform Bucket-Level Access (IAM)

  # Cost Control: Transition stale build artifacts to ARCHIVE storage class after 30 days
  lifecycle_rule {
    condition {
      age = 30
    }
    action {
      type          = "SetStorageClass"
      storage_class = "ARCHIVE"
    }
  }
}

# 2. Banking Policy Documents Corpus Storage Bucket
resource "google_storage_bucket" "analysis_docs_bucket" {
  name                        = "analysis_docs"
  project                     = var.project_id
  location                    = var.region
  force_destroy               = false
  public_access_prevention    = "enforced" # Security: Prevent accidental public access
  uniform_bucket_level_access = true       # Security: Enforce IAM-only access policies

  # Cost Control Rule 1: Transition documents to NEARLINE storage class after 14 days
  lifecycle_rule {
    condition {
      age = 14
    }
    action {
      type          = "SetStorageClass"
      storage_class = "NEARLINE"
    }
  }

  # Cost Control Rule 2: Transition documents to ARCHIVE storage class after 30 days
  lifecycle_rule {
    condition {
      age = 30
    }
    action {
      type          = "SetStorageClass"
      storage_class = "ARCHIVE"
    }
  }
}
