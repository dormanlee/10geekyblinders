import os
import json
import hashlib
import glob
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from google.genai import types
from corpus_loader import get_complete_corpus

app = FastAPI(title="AI-Agent-First Operating Model Analysis Platform")

# Optimization: Enable response GZip compression to reduce network egress bandwidth costs
app.add_middleware(GZipMiddleware, minimum_size=1000)

# Security: Restrict allowed HTTP methods and headers for API security
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

# Get project details from environment or default
PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT") or "hack-team-10geekyblinders"
LOCATION = "us-central1"

# Initialize GenAI Client using Vertex AI (authenticated via local ADC credentials)
try:
    client = genai.Client(vertexai=True, project=PROJECT_ID, location=LOCATION)
    print(f"GenAI Client initialized with Vertex AI (project: {PROJECT_ID}, location: {LOCATION})")
except Exception as e:
    print(f"Failed to initialize Vertex AI client: {str(e)}. Attempting Developer API client...")
    client = genai.Client()

# Load corpus at startup
CORPUS_TEXT, DOCUMENTS_METADATA = get_complete_corpus()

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

# Track active caches: { (model_name, cache_type): cache_object_name }
ACTIVE_CACHES = {}

def get_or_create_cache(model_name: str, cache_type: str = "chat") -> str:
    """Retrieves an existing active cache or creates a new one for the specified model and type."""
    global ACTIVE_CACHES
    cache_key = (model_name, cache_type)
    
    # Clean up name for display (must be lowercase alphanumeric or hyphens)
    safe_name = f"policy-docs-{model_name.replace('.', '-').replace('_', '-')}-{cache_type}"
    
    # 1. Check local in-memory lookup
    if cache_key in ACTIVE_CACHES:
        try:
            # Verify cache is still valid
            cache = client.caches.get(name=ACTIVE_CACHES[cache_key])
            return cache.name
        except Exception:
            # Expired or deleted
            pass
            
    # 2. Check cloud list for existing cache
    try:
        for c in client.caches.list():
            # In Vertex AI, name includes project/location path, display_name is custom
            if c.display_name == safe_name:
                ACTIVE_CACHES[cache_key] = c.name
                return c.name
    except Exception as e:
        print(f"Error checking cache list: {str(e)}")
        
    # 3. Choose correct system instruction
    if cache_type == "report":
        sys_instruction = SYSTEM_INSTRUCTION_REPORT
    elif model_name == "gemini-2.5-flash":
        sys_instruction = SYSTEM_INSTRUCTION_FAST
    else:
        sys_instruction = SYSTEM_INSTRUCTION_PRO

    # 4. Create a new context cache
    print(f"Creating new context cache for model {model_name} and type {cache_type} (Safe name: {safe_name})...")
    try:
        cache = client.caches.create(
            model=model_name,
            config=types.CreateCachedContentConfig(
                contents=[types.Content(role='user', parts=[types.Part.from_text(text=CORPUS_TEXT)])],
                system_instruction=sys_instruction,
                ttl="3600s", # 1 hour
                display_name=safe_name
            )
        )
        ACTIVE_CACHES[cache_key] = cache.name
        return cache.name
    except Exception as e:
        print(f"Failed to create cache: {str(e)}")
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

@app.get("/api/documents")
def get_documents():
    return {
        "documents": DOCUMENTS_METADATA,
        "total_characters": len(CORPUS_TEXT),
        "total_tokens_est": len(CORPUS_TEXT) // 4
    }

@app.get("/api/cache/status")
def get_cache_status():
    status = []
    for model_name, cache_name in ACTIVE_CACHES.items():
        try:
            cache = client.caches.get(name=cache_name)
            status.append({
                "model": model_name,
                "name": cache.name,
                "display_name": cache.display_name,
                "expires_at": str(cache.expire_time),
                "ttl": "Active"
            })
        except Exception:
            status.append({
                "model": model_name,
                "status": "Expired/Invalid"
            })
    return {"caches": status}

@app.post("/api/chat")
async def chat(request: ChatRequest):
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
        # If cache creation fails, fallback to passing context directly (slower, but works)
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
            response_stream = client.models.generate_content_stream(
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
                
            response = client.models.generate_content(model=model_name, contents=exec_prompt, config=config)
            full_report += response.text + "\n\n"
            yield f"data: {json.dumps({'type': 'CONTENT', 'content': response.text + '\n\n'})}\n\n"
        except Exception as e:
            yield f"data: {json.dumps({'type': 'ERROR', 'content': f'Executive Summary Error: {str(e)}'})}\n\n"

        for phase in phases:
            phase_name = phase["name"]
            yield f"data: {json.dumps({'type': 'STATUS', 'content': f'Executing {phase_name}...'})}\n\n"
            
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
                response = client.models.generate_content(
                    model=model_name,
                    contents=contents_input,
                    config=config
                )
                full_report += f"\n## {phase_name}\n\n" + response.text + "\n\n"
                yield f"data: {json.dumps({'type': 'CONTENT', 'content': f'## {phase_name}\n\n' + response.text + '\n\n'})}\n\n"
            except Exception as e:
                yield f"data: {json.dumps({'type': 'ERROR', 'content': f'Error in {phase_name}: {str(e)}'})}\n\n"
                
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

# Route for frontend static file hosting
@app.get("/")
def read_index():
    return FileResponse("static/index.html")

# Create static folder and files
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
