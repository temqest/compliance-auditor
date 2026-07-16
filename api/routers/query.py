from fastapi import APIRouter
from pydantic import BaseModel
from core.rag.retrieval import retrieve_relevant_chunks
from core.llm.client import generate_completion
from core.auditing.prompts import build_strict_auditor_prompt
from core.auditing.formatter import format_audit_response

router = APIRouter(prefix="/query", tags=["query"])

class QueryRequest(BaseModel):
    question: str
    limit: int = 5

@router.post("/")
async def ask_question(request: QueryRequest):
    # 1. Retrieve relevant chunks from Vector DB
    retrieved_chunks = retrieve_relevant_chunks(request.question, limit=request.limit)
    
    if not retrieved_chunks:
        return {
            "query": request.question,
            "answer": "No relevant documents found in the compliance database to answer your question.",
            "traceable_citations": []
        }
    
    # 2. Build the strict auditing prompt
    messages = build_strict_auditor_prompt(request.question, retrieved_chunks)
    
    # 3. Generate response from LLM
    llm_response = generate_completion(messages, task_type="reasoning")
    
    # 4. Format output with strict attribution
    final_response = format_audit_response(request.question, llm_response, retrieved_chunks)
    
    return final_response
