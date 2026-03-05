import re
from src.config import MIN_WORDS, MAX_WORDS


FORBIDDEN_UNITS = [
    "mm", "cm", "kg", "Nm", "volt", "amper", "HP", "cc", "psi"
]

FORBIDDEN_MATERIALS = [
    "alüminyum", "çelik", "karbon", "plastik", "metal", "titanyum"
]


def word_count(text: str) -> int:
    return len(text.split())


def contains_number(text: str) -> bool:
    return bool(re.search(r"\d", text))


def contains_forbidden_units(text: str) -> bool:
    return any(unit.lower() in text.lower() for unit in FORBIDDEN_UNITS)


def contains_forbidden_materials(text: str) -> bool:
    return any(mat.lower() in text.lower() for mat in FORBIDDEN_MATERIALS)


def contains_foreign_language(text: str) -> bool:
    # Basit kontrol: Türkçe karakter dışı CJK vs kontrolü
    return bool(re.search(r"[\u4e00-\u9fff]", text))


def validate(text: str) -> tuple[bool, str]:
    wc = word_count(text)

    if wc < MIN_WORDS or wc > MAX_WORDS:
        return False, f"Kelime sayısı uygun değil: {wc}"

    if contains_number(text):
        return False, "Sayı içeriyor"

    if contains_forbidden_units(text):
        return False, "Yasaklı birim içeriyor"

    if contains_forbidden_materials(text):
        return False, "Malzeme bilgisi içeriyor"

    if contains_foreign_language(text):
        return False, "Yabancı dil karakteri içeriyor"

    return True, "Geçerli"