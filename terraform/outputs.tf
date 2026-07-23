# ==============================================================================
# Terraform Outputs
# ==============================================================================

output "cloud_run_service_url" {
  description = "The public URL of the deployed Cloud Run Operating Model Analysis API service"
  value       = google_cloud_run_v2_service.operating_model_analysis_api.uri
}

output "artifact_registry_repository" {
  description = "The Docker Artifact Registry repository location"
  value       = google_artifact_registry_repository.app_repo.id
}

output "analysis_docs_bucket_name" {
  description = "The GCS bucket storing all policy & procedure analysis documents"
  value       = google_storage_bucket.analysis_docs_bucket.name
}

output "artifacts_bucket_name" {
  description = "The GCS bucket storing system build artifacts"
  value       = google_storage_bucket.analysis_bucket.name
}
