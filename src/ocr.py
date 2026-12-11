
import os
import pymupdf
import pytesseract
from PIL import Image

# Paths
INPUT_PDF = "Laws/National_Green_Tribunal_Act,_2010_0.pdf"
OUTPUT_TXT = "processed/extracted_text/National_Green_Tribunal_Act,_2010_0.txt"

# Tesseract installation
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

def extract_with_ocr():
    os.makedirs(os.path.dirname(OUTPUT_TXT), exist_ok=True)

    doc = pymupdf.open(INPUT_PDF)

    print(f"Document: {INPUT_PDF}")
    print(f"Total pages: {len(doc)}")

    results = []
    low_text_pages = []

    for page_number, page in enumerate(doc, start=1):
        print(f"Processing page {page_number}/{len(doc)}...")

        # Render page at 300 DPI in grayscale
        pix = page.get_pixmap(
            dpi=300,
            colorspace=pymupdf.csGRAY,
            alpha=False
        )

        image = Image.frombytes(
            "L",
            [pix.width, pix.height],
            pix.samples
        )

        # Extract text using English OCR
        text = pytesseract.image_to_string(
            image,
            lang="eng",
            config="--oem 1 --psm 6"
        )

        text = text.strip()

        if len(text) < 100:
            low_text_pages.append(page_number)

        results.append(
            f"\n\n========== PAGE {page_number} ==========\n\n{text}"
        )

        print(f"  Extracted characters: {len(text)}")

    doc.close()

    with open(OUTPUT_TXT, "w", encoding="utf-8") as file:
        file.write("\n".join(results))

    print("\nOCR COMPLETED")
    print(f"Output: {OUTPUT_TXT}")
    print(f"Total characters: {sum(len(x) for x in results)}")
    print(f"Low-text pages: {low_text_pages}")

if __name__ == "__main__":
    extract_with_ocr()

