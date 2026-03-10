import os
import json
import fitz  

INPUT_DIR = "Data/raw/papers"
OUTPUT_DIR = "Data/extracted/papers_text"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "papers.jsonl")


def extract_text_from_pdf(pdf_path):

    text = ""

    try:
        doc = fitz.open(pdf_path)

        for page in doc:
            text += page.get_text()

    except Exception as e:
        print(f"Error processing {pdf_path}: {e}")

    return text.strip()


def main():

    
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    
    open(OUTPUT_FILE, "w").close()

    print("Starting PDF extraction...\n")

    for filename in os.listdir(INPUT_DIR):

        if filename.endswith(".pdf"):

            pdf_path = os.path.join(INPUT_DIR, filename)

            print(f"Processing: {filename}")

            text = extract_text_from_pdf(pdf_path)

            record = {
                "source": "paper",
                "text": text,
                "metadata": {
                    "filename": filename
                }
            }

            with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")

    print("\nExtraction completed.")
    print(f"Output saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()