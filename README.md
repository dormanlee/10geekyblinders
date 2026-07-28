# 🧠 Team 10geekyblinders: AI-Agent-First Operating Model Analysis Platform

[![GCP Cloud Run](https://img.shields.io/badge/GCP_Cloud_Run-Deployed-brightgreen?style=flat&logo=googlecloud)](https://operating-model-analysis-api-847025459958.us-central1.run.app)
[![Google Vertex AI](https://img.shields.io/badge/Vertex_AI-Gemini_2.5-4285F4?style=flat&logo=google)](https://cloud.google.com/vertex-ai)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111.0-009688?style=flat&logo=fastapi)](https://fastapi.tiangolo.com)
[![License](https://img.shields.io/badge/Hackathon-TDI_2026-blue)](https://github.com/db-hackathon/10geekyblinders)

> **Live Web Platform URL**: [https://operating-model-analysis-api-847025459958.us-central1.run.app](https://operating-model-analysis-api-847025459958.us-central1.run.app)  
> **GCP Project ID**: `hack-team-10geekyblinders` | **Region**: `us-central1`

---

## 🌟 Overview

The **AI-Agent-First Operating Model Analysis Platform** is an enterprise-grade AI analytics solution designed to systematically evaluate banking operating models, extract manual process economics, identify AI transformation opportunities, and enforce EU/UK regulatory compliance (EU AI Act, GDPR Art. 22, DORA operational resilience).

Built using **Google Vertex AI (`gemini-2.5-flash` / `gemini-2.5-pro`)**, **FastAPI**, and **Google Cloud Storage**, the platform provides real-time streaming analysis, automated multi-section report generation, and instant policy document corpus caching.

---

## ⚡ Key Features

### 1. 🤖 Multi-Tiered Gemini AI Intelligence
- **Fast Tier (`gemini-2.5-flash`)**: High-speed, cost-optimized responses for quick policy lookups and routine queries.
- **Medium & Reasoning Tiers (`gemini-2.5-pro`)**: Deep analytical reasoning with live step-by-step thinking streams wrapped in `<thought>` tags for full transparency.

### 2. ⚡ Zero-Latency Context Caching
- **0ms Cache Hits**: In-memory TTL caching layer avoids repeated remote REST lookups to Vertex AI, eliminating 500ms–1500ms of API overhead per chat request.
- **Automatic Sync**: Policy documents in `policyDocs/` and `gs://analysis_docs/policies/` are cached with 1-hour rolling TTLs.

### 3. 📜 Evidence Discipline & Automated Citations
- Strict evidence discipline: every claim, financial estimate, or process gap is backed by explicit citations formatted as `[document name § section / page]`.
- No hallucinated figures: ratios and financial estimates are mathematically derived directly from the corpus.

### 4. 📊 Live Transformation Report Generator
- **Real-Time SSE Streaming**: Generates comprehensive 5-section enterprise transformation reports (Executive Summary, Operating Model Breakdown, Automation vs Agency, Regulatory Assessment, Strategic Roadmap).
- **Export & Storage**: Reports are automatically saved to `output/reports/` and backed up to `gs://analysis_docs/reports/`.

### 5. 🛡️ Enterprise Security Hardening
- **Path Traversal Defenses**: Enforced `os.path.basename()` sanitization and strict extension checks on all document and report management endpoints.
- **HTTP Security Headers**: Embedded middleware injecting `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `X-XSS-Protection: 1; mode=block`, `Referrer-Policy: strict-origin-when-cross-origin`, and `Strict-Transport-Security`.
- **Request & Upload Validation**: Maximum 25MB upload limit for `.docx`, `.txt`, `.pdf`, `.md` files and 10,000 character limit on chat requests.

### 6. 🚀 Cost & Infrastructure Controls
- **Response GZip Compression**: Reduces egress bandwidth usage by up to 70%.
- **GCS Storage Lifecycle**: Bucket objects transition to `NEARLINE` after 14 days and `ARCHIVE` after 30 days for maximum cost efficiency.
- **Cloud Run Autoscaling**: Configured with `--max-instances=2 --min-instances=0 --cpu-throttling` to automatically scale to zero when idle.

---

## 🏗️ Platform Architecture

```
                                  ┌─────────────────────────────────────────┐
                                  │      User Browser / Client UI           │
                                  └────────────────────┬────────────────────┘
                                                       │ HTTP / SSE Stream
                                                       ▼
                                  ┌─────────────────────────────────────────┐
                                  │    FastAPI Application (Cloud Run)      │
                                  │  - Security Headers & CORS Middleware   │
                                  │  - Zero-Latency In-Memory Context Cache │
                                  │  - StreamParser (<thought> Extractor)   │
                                  └──────────────┬───────────────────┬──────┘
                                                 │                   │
                         Vertex AI API Calls     │                   │ Cloud Storage Sync
                         (google-genai SDK)      ▼                   ▼
                                  ┌────────────────────┐   ┌────────────────────┐
                                  │  Google Vertex AI  │   │ GCP Cloud Storage  │
                                  │  Gemini 2.5 Flash  │   │  gs://analysis_docs│
                                  │   Gemini 2.5 Pro   │   │  /policies & /reports
                                  └────────────────────┘   └────────────────────┘
```

---

## 🔌 API Reference

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/health` | `GET` | Live container health check endpoint for Cloud Run load balancing. |
| `/api/documents` | `GET` | Lists all policy documents, corpus text character count, and estimated token count. |
| `/api/documents/upload` | `POST` | Uploads a `.docx`, `.txt`, `.pdf`, or `.md` file (max 25MB) to `policyDocs/` and GCS bucket. |
| `/api/documents/{filename}`| `DELETE` | Removes a document from local storage and GCP bucket, automatically reloading the corpus. |
| `/api/chat` | `POST` | Streams AI analysis via Server-Sent Events (SSE) with `<thought>` and `FINAL_RESPONSE` events. |
| `/api/reports/generate` | `POST` | Streams live section-by-section transformation report generation. |
| `/api/reports/export` | `POST` | Exports markdown reports to local disk and `gs://analysis_docs/reports/`. |
| `/api/reports` | `GET` | Lists all generated reports available locally and in Cloud Storage. |
| `/api/reports/{filename}` | `GET` | Retrieves report markdown content. |
| `/api/cache/status` | `GET` | Checks the status of active in-memory context caches. |

---

## 💻 Local Development Setup

### 1. Prerequisites
- Python 3.11+
- Google Cloud SDK (`gcloud`) with active authentication to project `hack-team-10geekyblinders`.

### 2. Environment Configuration
```powershell
# Clone the repository
git clone https://github.com/db-hackathon/10geekyblinders.git
cd 10geekyblinders

# Install dependencies
pip install -r requirements.txt

# Set required environment variables
$env:GOOGLE_GENAI_USE_ENTERPRISE="1"
$env:GOOGLE_CLOUD_PROJECT="hack-team-10geekyblinders"
$env:LOCATION="us-central1"
$env:GCP_BUCKET_NAME="analysis_docs"
```

### 3. Launching the Web Server
```powershell
uvicorn app:app --reload --port 8000
```
Open **[http://localhost:8000](http://localhost:8000)** in your browser to access the interactive web dashboard.

---

## 🚢 Deployment to GCP Cloud Run

To deploy the production-ready container to Cloud Run:

```powershell
gcloud run deploy operating-model-analysis-api `
  --source . `
  --region us-central1 `
  --project hack-team-10geekyblinders `
  --service-account workload@hack-team-10geekyblinders.iam.gserviceaccount.com `
  --max-instances 2 `
  --min-instances 0 `
  --cpu-throttling `
  --port 8080 `
  --set-env-vars GOOGLE_GENAI_USE_ENTERPRISE=1,GOOGLE_CLOUD_PROJECT=hack-team-10geekyblinders,LOCATION=us-central1 `
  --allow-unauthenticated
```

---

## 📋 Hackathon Environment Quick Reference

| Platform | Link | Purpose |
| :--- | :--- | :--- |
| **GCP Console** | [Console Link](https://console.cloud.google.com/?project=hack-team-10geekyblinders) | Cloud Infrastructure & Vertex AI |
| **Live App Endpoint** | [Cloud Run Service](https://operating-model-analysis-api-847025459958.us-central1.run.app) | Production Web Dashboard |
| **GitHub Repository** | [db-hackathon/10geekyblinders](https://github.com/db-hackathon/10geekyblinders) | Code Repository & CI/CD |
| **Cloud Storage** | [gs://analysis_docs](https://console.cloud.google.com/storage/browser/analysis_docs) | Policy Documents & Reports Bucket |

---

## 👥 Team
**Team 10geekyblinders** - TDI Global Hackathon 2026
