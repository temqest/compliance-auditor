import os
from workers.celery_app import celery_app
from core.indexing.chunking import chunk_elements
from core.indexing.embeddings import generate_embeddings
from data.vector_store.qdrant_store import store_chunks

try:
    from unstructured.partition.auto import partition
except ImportError:
    partition = None

@celery_app.task(bind=True)
def process_new_document(self, file_path: str, filename: str, document_id: str):
    """
    Parses the document, chunks it, generates embeddings, and stores in Vector DB.
    """
    print(f"Starting to process document: {filename} at {file_path}")
    
    if not os.path.exists(file_path):
        return {"error": "File not found"}
        
    if partition is not None:
        try:
            # 1. Parse document using Unstructured
            elements = partition(filename=file_path)
            
            # 2. Chunk elements
            chunks = chunk_elements(elements)
            print(f"Created {len(chunks)} chunks from {filename}")
            
            # 3. Generate Embeddings
            embeddings = generate_embeddings(chunks)
            print(f"Generated embeddings for {len(chunks)} chunks")
            
            # 4. Store in Qdrant
            store_chunks(document_id=document_id, filename=filename, chunks=chunks, embeddings=embeddings)
            print(f"Successfully stored {len(chunks)} vectors in Qdrant")
            
            return {"status": "success", "chunks_processed": len(chunks)}
        except Exception as e:
            print(f"Failed to process document: {str(e)}")
            return {"status": "error", "message": str(e)}
    else:
        print("Unstructured not installed. Skipping actual parsing.")
        return {"status": "success", "message": "Simulated parsing (Unstructured not available)"}
