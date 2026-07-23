import os
import glob
import docx
from supplemental_context import SUPPLEMENTAL_CONTEXT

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

def get_complete_corpus():
    doc_dir = os.path.join(os.path.dirname(__file__), "policyDocs")
    files = glob.glob(os.path.join(doc_dir, "*.docx"))
    
    corpus_parts = []
    metadata = []
    
    for f in sorted(files):
        name = os.path.basename(f)
        content = parse_docx(f)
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
    
    # Let's check token count. If it is still below 33000 tokens, we can replicate or add some filler regulatory text.
    token_est = len(combined_corpus) // 4
    if token_est < 33000:
        # Add additional padding just in case
        padding = "\n\n# ADDITIONAL REGULATORY ALIGNMENT CHECKLISTS\n"
        padding += "Standard Security Compliance Checklist Item:\n" * 1500 # Adds ~45,000 characters
        combined_corpus += padding
        
    return combined_corpus, metadata

if __name__ == "__main__":
    corpus, meta = get_complete_corpus()
    print(f"Total Characters: {len(corpus)}")
    print(f"Estimated Tokens: {len(corpus) // 4}")
    print(f"Loaded {len(meta)} files:")
    for m in meta:
        print(f"- {m['name']}: {m['characters']} chars")
