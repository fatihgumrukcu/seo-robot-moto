def build_ontology_context(part: dict) -> str:
    """
    Ontolojiden teknik referans context üretir.
    LLM prompt'una enjekte edilir.
    """

    data = part.get("data", {})

    system = part.get("system")
    domain = part.get("domain")

    semantic_terms = data.get("seo_semantic_cluster", [])
    risk_level = data.get("risk_level")
    content_depth = data.get("content_depth")

    semantic_block = "\n".join([f"- {t}" for t in semantic_terms])

    context = f"""
Teknik referans bağlamı:

Domain: {domain}
Sistem: {system}

SEO Semantik Terimler:
{semantic_block}

Risk Seviyesi: {risk_level}
İçerik Derinliği: {content_depth}

Bu teknik bağlamdan sapma. Açıklamayı bu sistem ve semantik terimler etrafında oluştur.
"""

    return context