from core.auditing.prompts import build_strict_auditor_prompt

def test_build_strict_auditor_prompt():
    chunks = [
        {"filename": "iso_standard.pdf", "text": "The password must be 12 chars.", "score": 0.95},
        {"filename": "hr_policy.pdf", "text": "Review access quarterly.", "score": 0.82}
    ]
    
    query = "What is the password policy?"
    
    messages = build_strict_auditor_prompt(query, chunks)
    
    # Should return system and user prompts
    assert len(messages) == 2
    assert messages[0]["role"] == "system"
    assert messages[1]["role"] == "user"
    
    # System prompt should enforce strict rules
    assert "STRICTLY" in messages[0]["content"]
    assert "outside knowledge" in messages[0]["content"]
    
    # User prompt should contain the context and query
    assert "iso_standard.pdf" in messages[1]["content"]
    assert "The password must be 12 chars." in messages[1]["content"]
    assert query in messages[1]["content"]
