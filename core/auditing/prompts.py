def build_strict_auditor_prompt(query: str, retrieved_chunks: list[dict]) -> list[dict]:
    """
    Constructs the prompt forcing the LLM to only answer based on context
    and requiring strict citations.
    """
    context_str = ""
    for i, chunk in enumerate(retrieved_chunks):
        context_str += f"\n--- Source [{i+1}] | Document: {chunk['filename']} ---\n"
        context_str += chunk['text'] + "\n"
        
    system_prompt = (
        "You are an Enterprise Regulatory Compliance AI Auditor. "
        "Your task is to answer user questions based STRICTLY on the provided source documents.\n"
        "RULES:\n"
        "1. Do NOT use outside knowledge.\n"
        "2. If the answer is not in the provided documents, state: 'I cannot find the answer in the provided documents.'\n"
        "3. You MUST cite your sources using the source number in brackets, e.g., [1] or [2], whenever you make a claim.\n"
    )
    
    user_prompt = f"Context Documents:\n{context_str}\n\nUser Question: {query}\n\nAnswer strictly based on the context:"
    
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]
