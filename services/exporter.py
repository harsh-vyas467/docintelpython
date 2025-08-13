import json
from data.database import SessionLocal
from data.models import Entity, Base, engine

# Create tables if not exist
Base.metadata.create_all(bind=engine)

def save_entities(entities, translate_func=None):
    db = SessionLocal()
    for ent in entities:
        translated = translate_func(ent["value"]) if translate_func else None
        db.add(Entity(
            name=ent.get("name"),
            type=ent.get("type"),
            value_original=ent.get("value"),
            value_translated=translated
        ))
    db.commit()
    db.close()

def export_entities_to_json(file_path="output.json"):
    db = SessionLocal()
    entities = db.query(Entity).all()
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(
            [
                {
                    "name": e.name,
                    "type": e.type,
                    "value_original": e.value_original,
                    "value_translated": e.value_translated
                }
                for e in entities
            ],
            f,
            ensure_ascii=False,
            indent=2
        )
    db.close()
