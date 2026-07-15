from google import genai
from google.genai import types
from config.settings import settings

def generate_completion(messages: list[dict]) -> str:
    """Sends a chat completion request to the Gemini LLM."""
    if settings.gemini_api_key == "sk-placeholder" or not settings.gemini_api_key:
        return "Simulated LLM Response: You need to configure GEMINI_API_KEY in your .env file to generate real answers."
        
    client = genai.Client(api_key=settings.gemini_api_key)
    
    system_instruction = ""
    user_prompt = ""
    
    # Parse our standard message list format
    for msg in messages:
        if msg["role"] == "system":
            system_instruction = msg["content"]
        elif msg["role"] == "user":
            user_prompt = msg["content"]
            
    response = client.models.generate_content(
        model=settings.llm_model,
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.0, # Zero temperature for strict compliance rules
        )
    )
    return response.text
