def chunk_elements(elements, max_chunk_size=500):
    """
    Very basic chunking logic grouping text elements into chunks of ~500 chars.
    In a full production scenario, this would use semantic chunking 
    or chunk by headers using the unstructured element metadata.
    """
    chunks = []
    current_chunk = []
    current_length = 0
    
    for element in elements:
        text = str(element)
        if current_length + len(text) > max_chunk_size and current_chunk:
            chunks.append(" ".join(current_chunk))
            current_chunk = []
            current_length = 0
            
        current_chunk.append(text)
        current_length += len(text)
        
    if current_chunk:
        chunks.append(" ".join(current_chunk))
        
    return chunks
