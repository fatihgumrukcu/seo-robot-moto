from src.ontology_rag import build_ontology_context

def build_prompt(part_name: str, data: dict, part: dict) -> str:

    ontology_context = build_ontology_context(part)

    semantic_terms = data.get("seo_semantic_cluster", [])
    semantic_list = "\n".join([f"- {t}" for t in semantic_terms])

    return f"""
{ontology_context}

Aşağıdaki motosiklet parçası için teknik ve SEO uyumlu açıklama yaz.

Parça: {part_name}
Sistem: {part['system']}
Domain: {part['domain']}

Metin içinde aşağıdaki SEO terimlerinin tamamını doğal ve anlamlı şekilde kullan:

{semantic_list}

Yazım Planı:

1. Parçanın motosiklet üzerindeki rolünü açıkla
2. Sistem içindeki işlevini detaylandır
3. Sürüş sırasında maruz kaldığı mekanik etkileri anlat
4. Parçanın sistem içindeki önemini değerlendir

ZORUNLU KURALLAR:

- Metinde yukarıdaki SEO terimlerinin tamamı geçmelidir
- 160 ile 240 kelime arasında yaz
- Türkçe yaz
- Rakam kullanma
- Teknik ölçü veya değer uydurma
- Malzeme türü belirtme
- Yeni mekanik sistem icat etme
- Başlık kullanma
- Madde işareti kullanma
- Akıcı ve teknik bir anlatım kullan
"""