resource "google_storage_bucket" "analysis_bucket" {
  name                        = "hack-team-10geekyblinders_artifacts"
  location                    = "europe-west1"
  force_destroy               = true
  public_access_prevention    = "enforced"
  uniform_bucket_level_access = true

  lifecycle_rule {
    condition {
      age = 30
    }
    action {
      type = "Delete"
    }
  }
}