import uuid
from qdrant_client import QdrantClient
from qdrant_client.http import models
from config.settings import settings

# Connect to Qdrant Server instead of a local file
client = QdrantClient(url=settings.qdrant_url)

# Ensure collection exists when this module is loaded
try:
    client.get_collection(settings.collection_name)
except Exception:
    try:
        # 384 is the dimension for all-MiniLM-L6-v2
        client.create_collection(
            collection_name=settings.collection_name,
            vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
        )
    except Exception as e:
        # Ignore 409 Conflict. This handles the race condition where both the 
        # API container and Worker container try to create it at the exact same millisecond.
        if "already exists" not in str(e) and getattr(e, "status_code", None) != 409:
            raise

def store_chunks(document_id: str, filename: str, chunks: list[str], embeddings: list[list[float]]):
    points = []
    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        point_id = str(uuid.uuid4())
        points.append(
            models.PointStruct(
                id=point_id,
                vector=embedding,
                payload={
                    "document_id": document_id,
                    "filename": filename,
                    "chunk_index": i,
                    "text": chunk
                }
            )
        )
    
    if points:
        client.upsert(
            collection_name=settings.collection_name,
            points=points
        )
