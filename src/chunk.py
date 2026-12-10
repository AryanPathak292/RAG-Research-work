import json
import re
from pathlib import Path
from typing import Dict, List, Any

# Regular expression pattern to detect Indian statutory sections/rules
# Examples matched: "3. Power of Central Government...", "SECTION 15. Penalty...", "Rule 5. Prohibition..."
SECTION_PATTERN = re.compile(
    r'^(?:SECTION|RULE|Section|Rule)?\s*(\d+[A-Z]?)\.\s+([^\n]+)', 
    re.MULTILINE
)

def parse_legal_document(file_path: Path) -> List[Dict[str, Any]]:
    """
    Parses an extracted text file into structured legal chunks.
    """
    doc_name = file_path.stem.replace("_", " ").title()
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Find section splits
    matches = list(SECTION_PATTERN.finditer(content))
    chunks = []

    for i, match in enumerate(matches):
        sec_num = match.group(1).strip()
        sec_title = match.group(2).strip()
        start_idx = match.start()
        end_idx = matches[i + 1].start() if i + 1 < len(matches) else len(content)

        raw_text = content[start_idx:end_idx].strip()
        
        # Enriched text for embedding context window
        contextualized_text = f"Document: {doc_name}\nSection: {sec_num} ({sec_title})\nText:\n{raw_text}"

        chunk = {
            "chunk_id": f"{file_path.stem}_sec_{sec_num}",
            "document": doc_name,
            "section_number": sec_num,
            "section_title": sec_title,
            "raw_text": raw_text,
            "contextualized_text": contextualized_text,
            "char_count": len(raw_text)
        }
        chunks.append(chunk)

    return chunks

def run_chunking_pipeline(input_dir: str, output_file: str):
    input_path = Path(input_dir)
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    all_chunks = []
    for txt_file in input_path.glob("*.txt"):
        print(f"Processing: {txt_file.name}")
        chunks = parse_legal_document(txt_file)
        all_chunks.extend(chunks)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(all_chunks, f, indent=2, ensure_ascii=False)

    print(f"\nChunking complete. Total chunks generated: {len(all_chunks)}")
    print(f"Saved to: {output_path.resolve()}")

if __name__ == "__main__":
    run_chunking_pipeline(
        input_dir="processed/extracted_text",
        output_file="processed/chunks/all_chunks.json"
    )