def generate_response(query: str, context: list, language: str):
    # Mocking the LLM response as per test instructions
    context_text = "\n".join([doc["content"] for doc in context])
    
    prefix = "Based on the retrieved medical guidelines:\n" if language == "en" else "取得された医療ガイドラインに基づくと:\n"
    
    return f"{prefix}\nQuery: {query}\n\nContext Found:\n{context_text}\n\n[Mock] Recommendation: Consult latest clinical standards."