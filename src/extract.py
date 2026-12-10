import fitz
import os

LAWS_DIR = "Laws"
OUTPUT_DIR = "processed/extracted_text"

os.makedirs(OUTPUT_DIR, exist_ok=True)

for filename in os.listdir(LAWS_DIR):

    if not filename.lower().endswith(".pdf"):
        continue

    pdf_path = os.path.join(LAWS_DIR, filename)

    print(f"Extracting: {filename}")

    document = fitz.open(pdf_path)

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    output_filename = os.path.splitext(filename)[0] + ".txt"
    output_path = os.path.join(OUTPUT_DIR, output_filename)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(text)

    print(f"Saved: {output_filename}")

print("\nPDF extraction completed.")