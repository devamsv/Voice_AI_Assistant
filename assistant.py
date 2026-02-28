from openai import OpenAI
from config import OPENAI_API_KEY, MODEL_NAME, TEMPERATURE

class VoiceAssistant:
    """Core voice assistant logic."""
    
    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.conversation_history = []
    
    def process_query(self, text):
        """Process user query and generate response."""
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": text
        })
        
        # Get response from LLM
        response = self.client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a helpful voice assistant. Keep responses concise and conversational."},
                *self.conversation_history[-5:]  # Last 5 messages for context
            ],
            temperature=TEMPERATURE,
            max_tokens=150  # Keep responses short for voice
        )
        
        assistant_response = response.choices[0].message.content
        
        # Add assistant response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_response
        })
        
        return assistant_response
    
    def reset_conversation(self):
        """Reset conversation history."""
        self.conversation_history = []