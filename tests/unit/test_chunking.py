from core.indexing.chunking import chunk_elements

def test_chunk_elements_basic():
    # Simulate a list of extracted elements (just strings for this test)
    elements = [
        "This is a short sentence. ",
        "Here is another one. ",
        "And a third one to make it longer."
    ]
    
    # Intentionally small chunk size to force a split
    chunks = chunk_elements(elements, max_chunk_size=50)
    
    assert len(chunks) > 0
    # Total length is ~80 chars. With a max of 50, it should split into at least 2 chunks.
    assert len(chunks) >= 2
    assert "This is a short sentence." in chunks[0]

def test_chunk_elements_empty():
    assert chunk_elements([]) == []
