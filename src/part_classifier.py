import json
import re
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "dictionaries" / "parts_dictionary_tr.json"


def load_ontology():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\sçğıöşü]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def extract_all_parts(ontology):

    parts = []

    for domain in ontology.get("domains", []):

        domain_name = domain.get("domain_tr")

        for subsystem in domain.get("subsystems", []):

            subsystem_name = subsystem.get("subsystem_tr")

            for part in subsystem.get("part_types", []):

                part_name = part.get("part_type_tr")

                if not part_name:
                    continue

                parts.append({
                    "name": part_name.lower(),
                    "raw_name": part_name,
                    "domain": domain_name,
                    "system": subsystem_name,
                    "subsystem": subsystem_name,
                    "data": part
                })

    print("TOTAL PARTS FOUND:", len(parts))

    return parts


def classify_product_title(title: str):

    ontology = load_ontology()
    parts = extract_all_parts(ontology)

    normalized_title = normalize_text(title)
    title_tokens = normalized_title.split()

    best_match = None
    best_score = 0

    for part in parts:

        part_tokens = part["name"].split()

        score = sum(1 for token in part_tokens if token in title_tokens)

        if score > best_score:
            best_score = score
            best_match = part

    if best_score == 0:
        return None

    return best_match