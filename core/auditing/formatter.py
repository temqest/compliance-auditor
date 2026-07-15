def format_audit_response(query: str, llm_response: str, retrieved_chunks: list[dict]) -> dict:
    """
    Packages the response with its traceable citations for the API endpoint.
    """
    citations = []
    for i, chunk in enumerate(retrieved_chunks):
        citations.append({
            "citation_id": f"[{i+1}]",
            "document_id": chunk["document_id"],
            "filename": chunk["filename"],
            "relevance_score": chunk["score"],
            "chunk_text": chunk["text"]
        })
        
    return {
        "query": query,
        "answer": llm_response,
        "traceable_citations": citations
    }
