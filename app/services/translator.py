def mock_translate(text: str, target_lang: str):
    # In a real scenario, use googletrans or transformers
    # Here we simply prepend a tag to indicate translation occurred
    if target_lang == "ja":
        return f"[Translated to JA] {text}"
    return f"[Translated to EN] {text}"