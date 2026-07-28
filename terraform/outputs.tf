# ==============================================================================
# Terraform Outputs Definition
# ==============================================================================

output "cloud_run_service_name" {
  description = "Name of the deployed Cloud Run service"
  value       = google_cloud_run_v2_service.operating_model_analysis_api.name
}

output "cloud_run_service_url" {
  description = "Live HTTPS endpoint URL of the deployed Cloud Run service"
  value       = google_cloud_run_v2_service.operating_model_analysis_api.uri
}

output "artifact_registry_repository" {
  description = "Docker Artifact Registry repository URI"
  value       = google_artifact_registry_repository.app_repo.id
}

output "analysis_docs_bucket_name" {
  description = "Name of the GCS bucket housing banking policy documents"
  value       = google_storage_bucket.analysis_docs_bucket.name
}

output "artifacts_bucket_name" {
  description = "Name of the GCS bucket housing build artifacts"
  value       = google_storage_bucket.analysis_bucket.name
}
