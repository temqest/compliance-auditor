from qdrant_client import QdrantClient
from config.settings import settings
from core.indexing.embeddings import generate_embeddings

client = QdrantClient(url=settings.qdrant_url)

def retrieve_relevant_chunks(query: str, limit: int = 5) -> list[dict]:
    """
    Embeds the user query and searches the Vector DB for the top k most relevant chunks.
    """
    # Generate embedding for the query (returns a list of lists, take first one)
    query_vector = generate_embeddings([query])[0]
    
    # Search Qdrant
    try:
        search_result = client.query_points(
            collection_name=settings.collection_name,
            query=query_vector,
            limit=limit
        ).points
    except Exception as e:
        print(f"Error querying Qdrant: {e}")
        return []
    
    # Format results
    retrieved = []
    for hit in search_result:
        retrieved.append({
            "chunk_id": hit.id,
            "document_id": hit.payload.get("document_id"),
            "filename": hit.payload.get("filename"),
            "text": hit.payload.get("text"),
            "score": hit.score
        })
        
    return retrieved
