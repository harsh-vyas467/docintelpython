from services.pdf_extractor import extract_text_from_pdf
from services.entity_extractor import extract_entities
from services.translator import translate_text
from services.exporter import save_entities, export_entities_to_json
from config.settings import TRANSLATE_TO_ENGLISH
import json

if __name__ == "__main__":
    pdf_path = "pdfs/sample.pdf"

    # Step 1: Extract text from PDF
    print("📄 Extracting text from PDF...")
    text = extract_text_from_pdf(pdf_path)

    # Step 2: Extract entities with Gemini
    print("🤖 Extracting entities via Gemini...")
    entities_json = extract_entities(text)

    try:
        entities = json.loads(entities_json)
    except json.JSONDecodeError:
        print("⚠️ Gemini returned invalid JSON, check prompt output")
        exit(1)

    # Step 3: Save to DB (translate if enabled)
    print("💾 Saving entities to database...")
    save_entities(
        entities,
        translate_func=(translate_text if TRANSLATE_TO_ENGLISH else None)
    )

    # Step 4: Export to JSON file
    export_entities_to_json("output.json")
    print("✅ Process completed! Data saved to DB and output.json")
