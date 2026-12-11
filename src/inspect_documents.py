
import os
import re

INPUT_DIR = "processed/extracted_text"


PATTERNS = [
    r"^(?:SECTION\s+)?\d+[A-Z]?\s*[\.\-–]?\s+[A-Z]",
    r"^(?:RULE\s+)?\d+[A-Z]?\s*[\.\-–]?\s+[A-Z]",
    r"^\d+(?:\.\d+)+\s+[A-Z]",
    r"^[A-Z][A-Z\s(),\-]{8,}$",
]

for filename in sorted(os.listdir(INPUT_DIR)):
    if not filename.lower().endswith(".txt"):
        continue

    path = os.path.join(INPUT_DIR, filename)

    with open(path, "r", encoding="utf-8") as file:
        text = file.read()

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    print("\n" + "=" * 90)
    print(f"DOCUMENT: {filename}")
    print(f"CHARACTERS: {len(text):,}")
    print(f"NON-EMPTY LINES: {len(lines):,}")

    print("\nFIRST 15 NON-EMPTY LINES:")
    for line in lines[:15]:
        print(line[:180])

    print("\nPOSSIBLE HEADINGS:")
    found = 0

    for line in lines:
        if any(re.match(pattern, line, re.IGNORECASE)
               for pattern in PATTERNS):
            print(line[:180])
            found += 1

            if found >= 15:
                break

    if found == 0:
        print("No candidate headings detected.")
