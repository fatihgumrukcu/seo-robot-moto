def build_prompt(part_name: str, data: dict, part: dict) -> str:

    semantic_terms = data.get("seo_semantic_cluster", [])

    semantic_list = "\n".join([f"- {term}" for term in semantic_terms])

    return f"""
Aşağıdaki motosiklet parçası için teknik ve SEO uyumlu bir açıklama yaz.

Parça: {part_name}
Sistem: {part['system']}
Domain: {part['domain']}

Metin içinde aşağıdaki SEO terimlerini doğal ve anlamlı şekilde kullan:

{semantic_list}

Yazım Planı:
1. Parçanın motosiklet üzerindeki genel rolünü açıkla
2. Sistem içindeki işlevini detaylandır
3. Sürüş sırasında maruz kaldığı mekanik etkileri anlat
4. Parçanın sistem içindeki önemini değerlendir

ZORUNLU KURALLAR:

- Metin içinde yukarıdaki SEO terimlerinin tamamını kullan
- 150 ile 220 kelime arasında yaz
- Türkçe yaz
- Rakam kullanma
- Teknik ölçü veya değer uydurma
- Malzeme türü belirtme
- Yeni mekanik sistem icat etme
- Başlık kullanma
- Madde işareti kullanma
- Akıcı ve teknik bir anlatım kullan
"""