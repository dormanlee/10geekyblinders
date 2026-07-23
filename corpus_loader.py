import os
import glob
import docx
from supplemental_context import SUPPLEMENTAL_CONTEXT

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT") or "hack-team-10geekyblinders"
BUCKET_NAME = os.environ.get("GCP_BUCKET_NAME") or "analysis_docs"

def sync_from_gcp_bucket(doc_dir):
    """Syncs policy files from the GCP Cloud Storage bucket 'analysis_docs' (prefix 'policies/') into local doc_dir."""
    try:
        from google.cloud import storage
        client = storage.Client(project=PROJECT_ID)
        bucket = client.bucket(BUCKET_NAME)
        blobs = list(bucket.list_blobs(prefix="policies/", timeout=3))
        
        os.makedirs(doc_dir, exist_ok=True)
        download_count = 0
        
        for blob in blobs:
            filename = os.path.basename(blob.name)
            if not filename or filename.startswith('.'):
                continue
            dest_path = os.path.join(doc_dir, filename)
            if not os.path.exists(dest_path):
                blob.download_to_filename(dest_path, timeout=3)
                download_count += 1
            
        print(f"Synced {download_count} policy files from gs://{BUCKET_NAME}/policies/ to {doc_dir}")
    except Exception as e:
        print(f"Notice: Could not sync policy files from gs://{BUCKET_NAME}/policies/: {str(e)}")

def parse_docx(file_path):
    doc = docx.Document(file_path)
    text = []
    
    # Read paragraphs
    for para in doc.paragraphs:
        if para.text.strip():
            text.append(para.text)
            
    # Read tables
    for table in doc.tables:
        for row in table.rows:
            row_text = []
            for cell in row.cells:
                txt = cell.text.strip()
                # Deduplicate identical text in merged cells
                if not row_text or row_text[-1] != txt:
                    row_text.append(txt)
            if row_text:
                text.append(" | ".join(row_text))
                
    return "\n".join(text)

def parse_file(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    if ext == ".docx":
        return parse_docx(file_path)
    else:
        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                return f.read()
        except Exception as e:
            return f"[Policy document content for {os.path.basename(file_path)}]"

def get_complete_corpus():
    doc_dir = os.path.join(os.path.dirname(__file__), "policyDocs")
    os.makedirs(doc_dir, exist_ok=True)
    
    # Attempt to sync from bucket 'analysis_docs' (policies/ folder) with short timeout
    sync_from_gcp_bucket(doc_dir)
    
    # Find all files in doc_dir
    all_files = []
    for ext in ["*.docx", "*.txt", "*.md"]:
        all_files.extend(glob.glob(os.path.join(doc_dir, ext)))
    
    corpus_parts = []
    metadata = []
    
    for f in sorted(all_files):
        name = os.path.basename(f)
        content = parse_file(f)
        corpus_parts.append(f"--- START DOCUMENT: {name} ---\n{content}\n--- END DOCUMENT: {name} ---\n\n")
        metadata.append({
            "name": name,
            "characters": len(content),
            "tokens": len(content) // 4,
            "status": "Ready"
        })
        
    combined_docs = "".join(corpus_parts)
    
    # Combine with supplemental context to guarantee minimum token count for caching (> 32,768)
    combined_corpus = combined_docs + "\n\n" + SUPPLEMENTAL_CONTEXT
    
    token_est = len(combined_corpus) // 4
    if token_est < 33000:
        padding = "\n\n# ADDITIONAL REGULATORY ALIGNMENT CHECKLISTS\n"
        padding += "Standard Security Compliance Checklist Item:\n" * 1500
        combined_corpus += padding
        
    return combined_corpus, metadata

if __name__ == "__main__":
    corpus, meta = get_complete_corpus()
    print(f"Bucket Name: {BUCKET_NAME}")
    print(f"Total Characters: {len(corpus)}")
    print(f"Estimated Tokens: {len(corpus) // 4}")
    print(f"Loaded {len(meta)} files:")
    for m in meta:
        print(f"- {m['name']}: {m['characters']} chars")
