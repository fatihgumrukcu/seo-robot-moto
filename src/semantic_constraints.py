def enforce_semantic_terms(text: str, semantic_terms: list):
    """
    LLM çıktısında ontology semantic kelimeleri kullanılmış mı kontrol eder
    """

    missing_terms = []

    lower_text = text.lower()

    for term in semantic_terms:
        if term.lower() not in lower_text:
            missing_terms.append(term)

    return missing_terms


def enforce_forbidden_terms(text: str, forbidden_terms: list):
    """
    Yasaklı terimleri kontrol eder
    """

    found = []

    lower_text = text.lower()

    for term in forbidden_terms:
        if term.lower() in lower_text:
            found.append(term)

    return found