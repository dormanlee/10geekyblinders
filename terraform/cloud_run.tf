# ==============================================================================
# Cloud Run v2 Service & Artifact Registry Provisioning
# Project: hack-team-10geekyblinders
# ==============================================================================

# 1. Artifact Registry Repository for Application Docker Images
resource "google_artifact_registry_repository" "app_repo" {
  provider      = google
  project       = var.project_id
  location      = var.region
  repository_id = "geekyblinders-repo"
  description   = "Docker container repository for AI Operating Model Analysis Platform"
  format        = "DOCKER"
}

# 2. Cloud Run v2 Service for AI Operating Model Analysis Engine
resource "google_cloud_run_v2_service" "operating_model_analysis_api" {
  provider = google
  name     = "operating-model-analysis-api"
  location = var.region
  project  = var.project_id

  template {
    # Security: Attach dedicated Workload Service Account (least privilege)
    service_account = var.workload_sa_email

    # Cost Control: Limit instance scaling
    scaling {
      min_instance_count = 0 # Scale down to 0 instances when idle
      max_instance_count = 2 # Maximum autoscaling ceiling
    }

    containers {
      name  = "analysis-platform"
      image = var.app_image

      ports {
        container_port = 8000
      }

      resources {
        limits = {
          cpu    = "1000m"
          memory = "512Mi"
        }
        cpu_idle = true # CPU throttling when no active HTTP requests
      }

      env {
        name  = "GOOGLE_CLOUD_PROJECT"
        value = var.project_id
      }

      env {
        name  = "GOOGLE_GENAI_USE_ENTERPRISE"
        value = "1"
      }

      env {
        name  = "LOCATION"
        value = var.region
      }

      env {
        name  = "BUCKET_NAME"
        value = google_storage_bucket.analysis_docs_bucket.name
      }
    }
  }

  traffic {
    type    = "TRAFFIC_TARGET_ALLOCATION_TYPE_LATEST"
    percent = 100
  }
}

# 3. Cloud Run Service IAM Policy (Invoker Role)
resource "google_cloud_run_v2_service_iam_member" "invoker" {
  project  = var.project_id
  location = google_cloud_run_v2_service.operating_model_analysis_api.location
  name     = google_cloud_run_v2_service.operating_model_analysis_api.name
  role     = "roles/run.invoker"
  member   = "allUsers"
}
