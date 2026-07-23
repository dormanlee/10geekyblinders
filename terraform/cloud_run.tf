# ==============================================================================
# Cloud Run v2 Service & Artifact Registry Provisioning
# Project: hack-team-10geekyblinders
# ==============================================================================

# 1. Artifact Registry Repository for Docker Container Images
resource "google_artifact_registry_repository" "app_repo" {
  provider      = google
  project       = var.project_id
  location      = "europe-west1"
  repository_id = "10geekyblinders-repo"
  description   = "Docker container repository for AI Operating Model Analysis Platform"
  format        = "DOCKER"
}

# 2. Cloud Run v2 Service for AI Operating Model Analysis Platform
resource "google_cloud_run_v2_service" "operating_model_analysis_api" {
  provider = google
  name     = "operating-model-analysis-api"
  location = "us-central1"
  project  = var.project_id

  template {
    # Attach dedicated Workload Service Account (least-privilege security)
    service_account = var.workload_sa_email

    scaling {
      min_instance_count = 0 # Scale to 0 when idle (Cost Optimization)
      max_instance_count = 2 # Autoscaling ceiling limit
    }

    containers {
      name  = "analysis-platform"
      image = "us-docker.pkg.dev/cloudrun/container/hello" # Replace with custom container image upon build

      ports {
        container_port = 8000
      }

      resources {
        limits = {
          cpu    = "1000m"
          memory = "512Mi"
        }
        cpu_idle = true # CPU throttling when no active requests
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
        value = "us-central1"
      }

      env {
        name  = "BUCKET_NAME"
        value = "analysis_docs"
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
  member   = "allUsers" # Or restrict to specific service account / group
}
