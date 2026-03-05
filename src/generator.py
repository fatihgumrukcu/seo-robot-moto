from src.llm import generate_text
from src.prompt_builder import build_prompt
from src.validator import validate, word_count
from src.semantic_constraints import enforce_semantic_terms
from src.config import MIN_WORDS, MAX_WORDS


def adjust_length(text: str, part_name: str):
    wc = word_count(text)

    if wc < MIN_WORDS:
        extra_prompt = f"""
Aşağıdaki metni genişlet.
Yeni bilgi uydurma.
Teknik değer ekleme.
Rakam kullanma.
Sadece açıklamayı derinleştir.

METİN:
{text}
"""
        return generate_text(extra_prompt)

    if wc > MAX_WORDS:
        shrink_prompt = f"""
Aşağıdaki metni anlamı bozmadan kısalt.
Rakam ekleme.
Teknik bilgi ekleme.

METİN:
{text}
"""
        return generate_text(shrink_prompt)

    return text


def generate_product_description(part: dict):

    part_name = part["raw_name"]
    part_data = part["data"]

    base_prompt = build_prompt(part_name, part_data, part)

    text = generate_text(base_prompt)
    semantic_terms = part_data.get("seo_semantic_cluster", [])

    missing_terms = enforce_semantic_terms(text, semantic_terms)

    if missing_terms:
        print("Eksik semantic terimler:", missing_terms)

    is_valid, reason = validate(text)

    if not is_valid:
        print("Validator uyarısı:", reason)

    return text