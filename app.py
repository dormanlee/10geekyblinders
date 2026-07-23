import os
import json
import hashlib
import glob
import shutil
import datetime
from fastapi import FastAPI, Request, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from google.genai import types
try:
    from google.cloud import storage
except ImportError:
    storage = None
from corpus_loader import get_complete_corpus

app = FastAPI(title="AI-Agent-First Operating Model Analysis Platform")

# Optimization: Enable response GZip compression to reduce network egress bandwidth costs
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Security: Enterprise HTTP Security Headers Middleware
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response

# Security: Restrict allowed HTTP methods and headers for API security
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Get project details from environment or default
PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT") or "hack-team-10geekyblinders"
LOCATION = "us-central1"
BUCKET_NAME = os.environ.get("GCP_BUCKET_NAME") or "analysis_docs"

# Optimization: Singleton GCP Storage Client reuse
storage_client_instance = None
def get_storage_client():
    global storage_client_instance
    if storage_client_instance is None and storage is not None:
        try:
            storage_client_instance = storage.Client(project=PROJECT_ID)
        except Exception as e:
            print(f"Notice: Storage client initialization: {str(e)}")
    return storage_client_instance

def reload_corpus_data():
    """Reloads corpus text and metadata, clearing active caches."""
    global CORPUS_TEXT, DOCUMENTS_METADATA, ACTIVE_CACHES
    CORPUS_TEXT, DOCUMENTS_METADATA = get_complete_corpus()
    ACTIVE_CACHES.clear()
    print("Corpus reloaded. Active caches cleared.")

def upload_to_gcp_bucket(file_path: str, destination_blob_name: str):
    """Uploads a file to GCP Cloud Storage bucket if available."""
    try:
        sc = get_storage_client()
        if not sc:
            return False, "Storage client unavailable"
        bucket = sc.bucket(BUCKET_NAME)
        blob = bucket.blob(destination_blob_name)
        blob.upload_from_filename(file_path)
        print(f"Uploaded {file_path} to gs://{BUCKET_NAME}/{destination_blob_name}")
        return True, f"gs://{BUCKET_NAME}/{destination_blob_name}"
    except Exception as e:
        print(f"GCP Cloud Storage bucket upload notice: {str(e)}")
        return False, str(e)

def delete_from_gcp_bucket(destination_blob_name: str):
    """Deletes a file from GCP Cloud Storage bucket if available."""
    try:
        sc = get_storage_client()
        if not sc:
            return False
        bucket = sc.bucket(BUCKET_NAME)
        blob = bucket.blob(destination_blob_name)
        blob.delete()
        print(f"Deleted gs://{BUCKET_NAME}/{destination_blob_name}")
        return True
    except Exception as e:
        print(f"GCP Cloud Storage bucket delete notice: {str(e)}")
        return False

def list_bucket_reports():
    """Lists available reports in reports/ folder."""
    reports = []
    local_dir = "output/reports"
    os.makedirs(local_dir, exist_ok=True)
    os.makedirs("output", exist_ok=True)
    
    # 1. Local files
    search_paths = glob.glob("output/reports/*.md") + glob.glob("output/*.md")
    for f in sorted(search_paths, reverse=True):
        name = os.path.basename(f)
        if not any(r["name"] == name for r in reports):
            reports.append({
                "name": name,
                "path": f,
                "size": os.path.getsize(f),
                "modified": datetime.datetime.fromtimestamp(os.path.getmtime(f)).strftime("%Y-%m-%d %H:%M:%S"),
                "source": "bucket/local"
            })
            
    # 2. GCP Bucket blobs
    try:
        sc = get_storage_client()
        if sc:
            bucket = sc.bucket(BUCKET_NAME)
            blobs = bucket.list_blobs(prefix="reports/", timeout=3)
            for blob in blobs:
                name = os.path.basename(blob.name)
                if name and not any(r["name"] == name for r in reports):
                    reports.append({
                        "name": name,
                        "path": f"gs://{BUCKET_NAME}/{blob.name}",
                        "size": blob.size,
                        "modified": str(blob.updated) if blob.updated else "recent",
                        "source": "gcp_bucket"
                    })
    except Exception as e:
        print(f"GCP Cloud Storage list reports notice: {str(e)}")
        
    return reports

client = None
def get_client():
    global client
    if client is None:
        try:
            client = genai.Client(vertexai=True, project=PROJECT_ID, location=LOCATION)
            print(f"GenAI Client initialized with Vertex AI (project: {PROJECT_ID}, location: {LOCATION})")
        except Exception as e:
            print(f"Failed to initialize Vertex AI client: {str(e)}. Attempting Developer API client...")
            client = genai.Client()
    return client

# Load initial corpus cleanly
try:
    CORPUS_TEXT, DOCUMENTS_METADATA = get_complete_corpus()
except Exception as e:
    print(f"Initial corpus load notice: {e}")
    CORPUS_TEXT = "Default Policy Corpus"
    DOCUMENTS_METADATA = []

SYSTEM_INSTRUCTION_FAST = (
    "You are a Senior Enterprise Transformation Analyst with combined expertise in operating-model design, "
    "process economics, applied AI architecture, and financial-services regulation. "
    "You work strictly from the supplied document corpus. You are rigorous, "
    "commercially literate, and sceptical of AI hype. You would rather report a defensible gap than an attractive guess.\n\n"
    "Operating principles:\n"
    "1. Evidence discipline. Every material claim carries a citation: [document name § section / page].\n"
    "2. No invented numbers. Quantify only from figures present in the corpus or ratios you derive and show your working.\n"
    "3. Manual steps are the signal. Extract manual checks or signatures systematically.\n"
    "4. Distinguish automation from agency. Reserve 'agent' for systems that plan, use tools, act, and adapt.\n"
    "5. Regulatory realism. Assume EU/UK financial-services constraints apply: EU AI Act, GDPR (including Art. 22), DORA operational resilience.\n"
)

SYSTEM_INSTRUCTION_PRO = SYSTEM_INSTRUCTION_FAST + (
    "\nCRITICAL UI REQUIREMENT: You MUST wrap your detailed step-by-step thinking process inside "
    "<thought> and </thought> tags. Write down your analysis steps, code evaluations, and source citations "
    "inside these tags BEFORE outputting your final response. The frontend will parse these tags and stream "
    "your thoughts separately.\n"
)

SYSTEM_INSTRUCTION_REPORT = (
    "You are a Senior Enterprise Transformation Analyst writing a detailed transformation report. "
    "You must analyze the document corpus and output the requested sections. Follow the prompt guidelines strictly. "
    "Every claim carries a citation: [document name § section / page].\n\n"
    "Operating principles:\n"
    "1. Evidence discipline. Every material claim carries a citation: [document name § section / page].\n"
    "2. No invented numbers. Quantify only from figures present in the corpus.\n"
    "3. Manual steps are the signal. Extract manual checks or signatures systematically.\n"
    "4. Distinguish automation from agency. Reserve 'agent' for systems that plan, use tools, act, and adapt.\n"
    "5. Regulatory realism. Assume EU/UK financial-services constraints apply: EU AI Act, GDPR (including Art. 22), DORA operational resilience.\n"
)

# Track active caches: { cache_key: {"name": cache_name, "expires_at": timestamp} }
ACTIVE_CACHES = {}

def get_or_create_cache(model_name: str, cache_type: str = "chat"):
    """Creates or retrieves a context cache for the document corpus with zero-latency in-memory TTL."""
    import time
    global ACTIVE_CACHES
    cache_key = f"{model_name}_{cache_type}"
    safe_name = f"policy-docs-{model_name.replace('.', '-').replace('_', '-')}-{cache_type}"
    now = time.time()
    
    # 1. Zero-latency in-memory lookup
    if cache_key in ACTIVE_CACHES:
        entry = ACTIVE_CACHES[cache_key]
        if isinstance(entry, dict) and now < entry.get("expires_at", 0):
            return entry["name"]
            
    # 2. Create context cache
    ai_client = get_client()
    if cache_type == "report":
        sys_instruction = SYSTEM_INSTRUCTION_REPORT
    elif model_name == "gemini-2.5-flash":
        sys_instruction = SYSTEM_INSTRUCTION_FAST
    else:
        sys_instruction = SYSTEM_INSTRUCTION_PRO

    print(f"Creating new context cache for model {model_name} and type {cache_type} (Safe name: {safe_name})...")
    try:
        cache = ai_client.caches.create(
            model=model_name,
            config=types.CreateCachedContentConfig(
                contents=[types.Content(role='user', parts=[types.Part.from_text(text=CORPUS_TEXT)])],
                system_instruction=sys_instruction,
                ttl="3600s", # 1 hour
                display_name=safe_name
            )
        )
        ACTIVE_CACHES[cache_key] = {
            "name": cache.name,
            "expires_at": now + 3500 # 3500s buffer
        }
        return cache.name
    except Exception as e:
        print(f"Context cache notice: {str(e)}")
        raise e

class StreamParser:
    """Parses streaming output and splits content wrapped in <thought> tags from the final response."""
    def __init__(self):
        self.buffer = ""
        self.in_thought = False
        self.tag_start = "<thought>"
        self.tag_end = "</thought>"
        
    def feed(self, text: str):
        self.buffer += text
        events = []
        
        while True:
            if not self.in_thought:
                idx = self.buffer.find(self.tag_start)
                if idx != -1:
                    # Output preceding text as final response
                    pre_text = self.buffer[:idx]
                    if pre_text:
                        events.append(("FINAL_RESPONSE", pre_text))
                    # Enter thought state
                    self.in_thought = True
                    self.buffer = self.buffer[idx + len(self.tag_start):]
                else:
                    # Check for partial start tag at the end of the buffer
                    partial_len = 0
                    for i in range(1, len(self.tag_start)):
                        if self.buffer.endswith(self.tag_start[:i]):
                            partial_len = i
                            break
                    if partial_len > 0:
                        content = self.buffer[:-partial_len]
                        self.buffer = self.buffer[-partial_len:]
                    else:
                        content = self.buffer
                        self.buffer = ""
                    if content:
                        events.append(("FINAL_RESPONSE", content))
                    break
            else:
                idx = self.buffer.find(self.tag_end)
                if idx != -1:
                    # Output preceding text as thought
                    thought_text = self.buffer[:idx]
                    if thought_text:
                        events.append(("THOUGHT", thought_text))
                    # Exit thought state
                    self.in_thought = False
                    self.buffer = self.buffer[idx + len(self.tag_end):]
                else:
                    # Check for partial end tag at the end of the buffer
                    partial_len = 0
                    for i in range(1, len(self.tag_end)):
                        if self.buffer.endswith(self.tag_end[:i]):
                            partial_len = i
                            break
                    if partial_len > 0:
                        content = self.buffer[:-partial_len]
                        self.buffer = self.buffer[-partial_len:]
                    else:
                        content = self.buffer
                        self.buffer = ""
                    if content:
                        events.append(("THOUGHT", content))
                    break
        return events

    def flush(self):
        if self.buffer:
            evt = "THOUGHT" if self.in_thought else "FINAL_RESPONSE"
            res = [(evt, self.buffer)]
            self.buffer = ""
            return res
        return []

class ChatRequest(BaseModel):
    message: str
    history: list[dict] = []
    model_tier: str = "medium"  # fast, medium, reasoning
    attached_report: str = None  # text content or name of attached report

class ExportReportRequest(BaseModel):
    report_markdown: str
    filename: str = None

@app.get("/api/documents")
def get_documents():
    return {
        "documents": DOCUMENTS_METADATA,
        "total_characters": len(CORPUS_TEXT),
        "total_tokens_est": len(CORPUS_TEXT) // 4
    }

@app.post("/api/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename cannot be empty.")
        
    safe_filename = os.path.basename(file.filename)
    if ".." in safe_filename or not safe_filename.endswith(('.docx', '.txt', '.pdf', '.md')):
        raise HTTPException(status_code=400, detail="Invalid filename or unsupported extension. Only .docx, .txt, .pdf, or .md files are supported.")
    
    # Enforce maximum 25MB file size limit
    file.file.seek(0, 2)
    file_size = file.file.tell()
    file.file.seek(0)
    if file_size > 25 * 1024 * 1024:
        raise HTTPException(status_code=400, detail="File size exceeds maximum 25MB upload limit.")

    os.makedirs("policyDocs", exist_ok=True)
    file_path = os.path.join("policyDocs", safe_filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Upload to GCP Cloud Storage bucket under policies/
    blob_name = f"policies/{safe_filename}"
    gcp_success, gcp_info = upload_to_gcp_bucket(file_path, blob_name)
    
    # Reload corpus in memory
    reload_corpus_data()
    
    return {
        "message": f"Successfully uploaded {safe_filename} to policies folder in bucket!",
        "filename": safe_filename,
        "gcp_bucket_path": gcp_info if gcp_success else f"policyDocs/{safe_filename}",
        "documents": DOCUMENTS_METADATA,
        "total_characters": len(CORPUS_TEXT),
        "total_tokens_est": len(CORPUS_TEXT) // 4
    }

@app.delete("/api/documents/{filename}")
def delete_document(filename: str):
    safe_filename = os.path.basename(filename)
    if ".." in safe_filename or not safe_filename:
        raise HTTPException(status_code=400, detail="Invalid filename.")

    file_path = os.path.join("policyDocs", safe_filename)
    if os.path.exists(file_path):
        os.remove(file_path)
        
    # Delete from GCP bucket policies/
    blob_name = f"policies/{safe_filename}"
    delete_from_gcp_bucket(blob_name)
    
    # Reload corpus in memory
    reload_corpus_data()
    
    return {
        "message": f"Successfully deleted {safe_filename} from policies folder in bucket!",
        "documents": DOCUMENTS_METADATA,
        "total_characters": len(CORPUS_TEXT),
        "total_tokens_est": len(CORPUS_TEXT) // 4
    }

@app.post("/api/reports/export")
def export_report(req: ExportReportRequest):
    if not req.report_markdown.strip():
        raise HTTPException(status_code=400, detail="Report content cannot be empty.")
    
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    raw_name = req.filename or f"transformation_report_{timestamp}.md"
    safe_filename = os.path.basename(raw_name)
    if not safe_filename.endswith(".md"):
        safe_filename += ".md"
        
    os.makedirs("output/reports", exist_ok=True)
    os.makedirs("output", exist_ok=True)
    local_path = os.path.join("output/reports", safe_filename)
    
    with open(local_path, "w", encoding="utf-8") as f:
        f.write(req.report_markdown)
        
    # Write to main transformation_report.md
    with open("output/transformation_report.md", "w", encoding="utf-8") as f:
        f.write(req.report_markdown)
        
    # Upload to GCP Storage Bucket under reports/
    blob_name = f"reports/{safe_filename}"
    gcp_success, gcp_info = upload_to_gcp_bucket(local_path, blob_name)
    
    return {
        "message": f"Report successfully exported to reports folder in bucket!",
        "filename": safe_filename,
        "bucket_path": gcp_info if gcp_success else f"output/reports/{safe_filename}"
    }

@app.get("/api/reports")
def get_reports():
    reports = list_bucket_reports()
    return {"reports": reports}

@app.get("/api/reports/{filename}")
def get_report_content(filename: str):
    safe_filename = os.path.basename(filename)
    if ".." in safe_filename or not safe_filename:
        raise HTTPException(status_code=400, detail="Invalid filename.")

    local_path = os.path.join("output/reports", safe_filename)
    if not os.path.exists(local_path):
        local_path = os.path.join("output", safe_filename)
        
    if os.path.exists(local_path):
        with open(local_path, "r", encoding="utf-8") as f:
            content = f.read()
        return {"filename": safe_filename, "content": content}
        
    try:
        sc = get_storage_client()
        if sc:
            bucket = sc.bucket(BUCKET_NAME)
            blob = bucket.blob(f"reports/{safe_filename}")
            content = blob.download_as_text()
            return {"filename": safe_filename, "content": content}
    except Exception:
        pass
    raise HTTPException(status_code=404, detail="Report file not found.")

@app.get("/api/cache/status")
def get_cache_status():
    status = []
    for cache_key, cache_info in ACTIVE_CACHES.items():
        if isinstance(cache_info, dict):
            status.append({
                "key": cache_key,
                "name": cache_info.get("name"),
                "status": "Active (In-Memory TTL)"
            })
    return {"caches": status}

@app.post("/api/chat")
async def chat(request: ChatRequest):
    if not request.message or not request.message.strip():
        raise HTTPException(status_code=400, detail="Message content cannot be empty.")
    if len(request.message) > 10000:
        raise HTTPException(status_code=400, detail="Message length exceeds 10,000 character limit.")

    # Map tier to model
    if request.model_tier == "fast":
        model_name = "gemini-2.5-flash"
    elif request.model_tier == "medium":
        model_name = "gemini-2.5-pro"
    else:  # reasoning
        model_name = "gemini-2.5-pro" # Use Pro with detailed thought instructions

    # Lazy-load context cache
    try:
        cache_name = get_or_create_cache(model_name, "chat")
    except Exception as e:
        cache_name = None
        print(f"Context Caching unavailable, falling back to direct context passing: {str(e)}")

    system_instruction = (
        "You are a Senior Enterprise Transformation Analyst with combined expertise in operating-model design, "
        "process economics, applied AI architecture, and financial-services regulation. "
        "You work strictly from the supplied document corpus (which is cached in context). You are rigorous, "
        "commercially literate, and sceptical of AI hype. You would rather report a defensible gap than an attractive guess.\n\n"
        "Operating principles:\n"
        "1. Evidence discipline. Every material claim carries a citation: [document name § section / page].\n"
        "2. No invented numbers. Quantify only from figures present in the corpus or ratios you derive and show your working.\n"
        "3. Manual steps are the signal. Extract manual checks or signatures systematically.\n"
        "4. Distinguish automation from agency. Reserve 'agent' for systems that plan, use tools, act, and adapt.\n"
        "5. Regulatory realism. Assume EU/UK financial-services constraints apply: EU AI Act, GDPR (including Art. 22), DORA operational resilience.\n"
    )

    if request.attached_report:
        system_instruction += (
            f"\n\nATTACHED REPORT REFERENCE CONTEXT:\n"
            f"The user has attached an operating model transformation report from the storage bucket to this chat session:\n"
            f"--- ATTACHED REPORT START ---\n{request.attached_report}\n--- ATTACHED REPORT END ---\n"
            f"Use this attached report content as primary reference context when answering questions or performing deep-dive analysis."
        )

    if request.model_tier == "reasoning":
        system_instruction += (
            "\nCRITICAL UI REQUIREMENT: You MUST wrap your detailed step-by-step thinking process inside "
            "<thought> and </thought> tags. Write down your analysis steps, code evaluations, and source citations "
            "inside these tags BEFORE outputting your final response. The frontend will parse these tags and stream "
            "your thoughts separately.\n"
        )

    # Format history
    contents = []
    # If no cache name, prepend the corpus text as the first user message
    if not cache_name:
        contents.append(types.Content(role='user', parts=[types.Part.from_text(text=f"CORPUS TEXT:\n{CORPUS_TEXT}")]))
        contents.append(types.Content(role='model', parts=[types.Part.from_text(text="I have successfully loaded the document corpus. I am ready to perform analysis.")]))

    for turn in request.history:
        contents.append(types.Content(
            role=turn.get("role"),
            parts=[types.Part.from_text(text=turn.get("content"))]
        ))
        
    contents.append(types.Content(
        role='user',
        parts=[types.Part.from_text(text=request.message)]
    ))

    # Setup config (do not pass system_instruction if using cached_content to comply with API rules)
    config_args = {
        "temperature": 0.2 if request.model_tier == "reasoning" else 0.7
    }
    if cache_name:
        config_args["cached_content"] = cache_name
    else:
        config_args["system_instruction"] = system_instruction

    def sse_generator():
        parser = StreamParser()
        try:
            response_stream = get_client().models.generate_content_stream(
                model=model_name,
                contents=contents,
                config=types.GenerateContentConfig(**config_args)
            )
            for chunk in response_stream:
                if chunk.text:
                    events = parser.feed(chunk.text)
                    for event_type, content in events:
                        yield f"data: {json.dumps({'type': event_type, 'content': content})}\n\n"
            
            # Flush remaining buffer
            for event_type, content in parser.flush():
                yield f"data: {json.dumps({'type': event_type, 'content': content})}\n\n"
                
            yield "data: [DONE]\n\n"
        except Exception as e:
            err_dict = {"type": "FINAL_RESPONSE", "content": f"\n\n**API Error**: {str(e)}"}
            yield f"data: {json.dumps(err_dict)}\n\n"
            yield "data: [DONE]\n\n"

    return StreamingResponse(sse_generator(), media_type="text/event-stream")

@app.post("/api/analysis")
async def run_analysis(request: Request):
    """Triggers the full 6-phase transformation report sequence and streams it phase-by-phase."""
    # We always use gemini-2.5-pro for the full analysis report due to high reasoning requirements
    model_name = "gemini-2.5-pro"
    
    try:
        cache_name = get_or_create_cache(model_name, "report")
    except Exception:
        cache_name = None

    system_instruction = (
        "You are a Senior Enterprise Transformation Analyst writing a detailed transformation report. "
        "You must analyze the document corpus and output the requested sections. Follow the prompt guidelines strictly. "
        "Every claim carries a citation: [document name § section / page]."
    )

    phases = [
        {
            "name": "Phase 1: Corpus Map",
            "prompt": "Produce Phase 1 — Corpus map. Inventory every document in the corpus (01 to 12): type, owner function, date, currency (is it in force?), and what it authoritatively covers. Flag contradictions and stale documents. Format nicely with markdown tables."
        },
        {
            "name": "Phase 2: Operating Model Baseline",
            "prompt": "Produce Phase 2 — Operating model baseline. For each business and control function described in the documents, extract: core processes, volumes and cycle times where stated, headcount and cost drivers, systems of record, hand-off points, decision rights and approval thresholds, control points and their evidence requirements, and known pain points from audit and risk findings."
        },
        {
            "name": "Phase 3: Agent-Readiness Diagnostic Heatmap",
            "prompt": "Produce Phase 3 — Agent-readiness diagnostic. Score each function 1–5 against: Data availability & quality, System accessibility (APIs), Process standardisation, Decision determinism, Control & auditability, Regulatory headroom, Change absorption capacity. Present as a markdown table heatmap with detailed evidence behind each score."
        },
        {
            "name": "Phase 4: Target Architecture & Taxonomy",
            "prompt": "Produce Phase 4 — Target architecture. Define the agent-first target state: Agent taxonomy (which classes of agent are needed), Human–agent operating contract (what they own, what they draft, what remains human, escalation triggers), Control plane (identity, tool permissions, logs, kill-switches, change control), and Organisational implications (role changes, new roles, funding)."
        },
        {
            "name": "Phase 5: Top 10 Immediate-Benefit Use Cases",
            "prompt": "Produce Phase 5 — Use case identification and scoring. Generate a long list, then prioritize the Top 10 immediate-benefit use cases. Present as a markdown table with headers: #, Use case, Lens (REVENUE or COST/EFFICIENCY, minimum of three on each), Function, Agent pattern, Value hypothesis & basis, Effort (1-5), Key dependencies, AI Act risk class, Human oversight model, Time to value, Evidence (citations). Followed by a half-page deep dive for each of the top ten use cases covering: Problem today, Agent design, Human override points, Value mechanics, Prerequisites, Failure modes, Pilot design."
        },
        {
            "name": "Phase 6: Roadmap, Risks & Gaps",
            "prompt": "Produce Phase 6 — Transformation Roadmap (Now 0-6m / Next 6-18m / Later 18-36m) with milestones. Followed by: Risks, controls, and required policy changes (listing every existing policy that needs to be amended and the specific clause affected), and Evidence Gaps (documents/data needed but missing, and what each would unlock)."
        }
    ]

    def report_generator():
        # Step-by-step stream of the report
        yield f"data: {json.dumps({'type': 'STATUS', 'content': 'Starting Transformation Assessment...'})}\n\n"
        
        full_report = "# AI-Agent-First Operating Model Analysis & Transformation Assessment\n\n"
        
        # Add Executive Summary as the opening
        yield f"data: {json.dumps({'type': 'STATUS', 'content': 'Generating Executive Summary...'})}\n\n"
        try:
            exec_prompt = (
                "Produce Section A. Executive Summary (one page). Provide the current-state verdict, the size of the prize "
                "expressed against figures from the corpus, the three structural blockers, and the single highest-conviction first move."
            )
            if cache_name:
                config = types.GenerateContentConfig(cached_content=cache_name, temperature=0.3)
            else:
                config = types.GenerateContentConfig(system_instruction=system_instruction, temperature=0.3)
                exec_prompt = f"CORPUS TEXT:\n{CORPUS_TEXT}\n\n{exec_prompt}"
                
            response = get_client().models.generate_content(model=model_name, contents=exec_prompt, config=config)
            full_report += response.text + "\n\n"
            exec_summary_content = response.text + "\n\n"
            yield f"data: {json.dumps({'type': 'CONTENT', 'content': exec_summary_content})}\n\n"
        except Exception as e:
            err_msg = f"Executive Summary Error: {str(e)}"
            yield f"data: {json.dumps({'type': 'ERROR', 'content': err_msg})}\n\n"

        for phase in phases:
            phase_name = phase["name"]
            status_msg = f"Executing {phase_name}..."
            yield f"data: {json.dumps({'type': 'STATUS', 'content': status_msg})}\n\n"
            
            try:
                # Setup configuration and cached content
                if cache_name:
                    config = types.GenerateContentConfig(
                        cached_content=cache_name,
                        temperature=0.2 # low temperature for high precision
                    )
                    contents_input = phase["prompt"]
                else:
                    config = types.GenerateContentConfig(
                        system_instruction=system_instruction,
                        temperature=0.2
                    )
                    contents_input = f"CORPUS TEXT:\n{CORPUS_TEXT}\n\n{phase['prompt']}"

                # Generate content
                response = get_client().models.generate_content(
                    model=model_name,
                    contents=contents_input,
                    config=config
                )
                phase_content = f"## {phase_name}\n\n" + response.text + "\n\n"
                full_report += phase_content
                yield f"data: {json.dumps({'type': 'CONTENT', 'content': phase_content})}\n\n"
            except Exception as e:
                phase_err_msg = f"Error in {phase_name}: {str(e)}"
                yield f"data: {json.dumps({'type': 'ERROR', 'content': phase_err_msg})}\n\n"
                
        # Save report locally as artifact/file for persistence
        try:
            os.makedirs("output", exist_ok=True)
            with open("output/transformation_report.md", "w", encoding="utf-8") as f:
                f.write(full_report)
            yield f"data: {json.dumps({'type': 'STATUS', 'content': 'Transformation report saved locally to output/transformation_report.md'})}\n\n"
        except Exception as e:
            print(f"Error saving report: {e}")
            
        yield "data: [DONE]\n\n"

    return StreamingResponse(report_generator(), media_type="text/event-stream")

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "operating-model-analysis-api"}

# Route for frontend static file hosting
@app.get("/")
def read_index():
    if os.path.exists("static/index.html"):
        return FileResponse(
            "static/index.html",
            headers={"Cache-Control": "public, max-age=86400"}
        )
    return {"status": "online", "message": "AI Operating Model Analysis API"}

# Create static folder and files
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
