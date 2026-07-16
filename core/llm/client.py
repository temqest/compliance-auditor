from groq import Groq
from config.settings import settings

def generate_completion(messages: list[dict], task_type: str = "text_to_text") -> str:
    """Sends a chat completion request to the Groq LLM with task routing."""
    if settings.ai_api_key == "sk-placeholder" or not settings.ai_api_key:
        return "Simulated LLM Response: You need to configure AI_API_KEY in your .env file to generate real answers."
        
    client = Groq(api_key=settings.ai_api_key)
    
    # Route to the appropriate model based on task_type
    if task_type == "reasoning":
        model = settings.model_reasoning
    elif task_type == "function_calling":
        model = settings.model_function_calling
    else:
        model = settings.model_text_to_text
            
    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.0, # Zero temperature for strict compliance rules
    )
    return response.choices[0].message.content
