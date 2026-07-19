"""
PART 2: Groq API Client
Handles all Groq API interactions
"""

import requests
import streamlit as st
from config import Config

class GroqClient:
    """Handles all Groq API interactions"""
    
    def __init__(self):
        """Initialize Groq client"""
        self.api_key = Config.GROQ_API_KEY
        self.api_url = Config.GROQ_API_URL
        self.model = Config.GROQ_MODEL
        self.conversation_history = []
    
    def _call_api(self, messages, temperature=Config.TEMPERATURE):
        """Make API call to Groq"""
        try:
            payload = {
                "model": self.model,
                "messages": messages,
                "temperature": temperature,
                "max_tokens": Config.MAX_TOKENS,
                "top_p": Config.TOP_P,
            }
            
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            response = requests.post(
                self.api_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                if 'choices' in result and len(result['choices']) > 0:
                    return result['choices'][0]['message']['content']
                return None
            else:
                error_msg = response.json().get('error', {}).get('message', response.text)
                st.error(f"⚠️ Groq API Error: {error_msg}")
                return None
                
        except Exception as e:
            st.error(f"⚠️ API Error: {str(e)}")
            return None
    
    def start_new_chat(self, system_prompt):
        """Start a new chat session"""
        self.conversation_history = [
            {"role": "system", "content": system_prompt}
        ]
        
        messages = self.conversation_history + [
            {"role": "user", "content": "Begin the story now."}
        ]
        
        response = self._call_api(messages)
        
        if response:
            self.conversation_history.append({
                "role": "assistant",
                "content": response
            })
        
        return response
    
    def send_message(self, message):
        """Send a message and continue conversation"""
        self.conversation_history.append({
            "role": "user",
            "content": message
        })
        
        response = self._call_api(self.conversation_history)
        
        if response:
            self.conversation_history.append({
                "role": "assistant",
                "content": response
            })
        
        return response
    
    def get_retry_response(self, error_message):
        """Ask for correction if JSON parsing fails"""
        correction_prompt = f"""
        Previous response had an error: {error_message}
        
        Please respond with valid JSON only. The JSON must have these keys:
        - "story_text": narrative paragraph
        - "image_prompt": visual description
        - "options": list of 2-3 choices
        
        Respond with valid JSON now:
        """
        return self.send_message(correction_prompt)

# Test the client
if __name__ == "__main__":
    print("Testing Groq Client...")
    client = GroqClient()
    
    if Config.GROQ_API_KEY:
        response = client.start_new_chat("Say 'Hello, World!' in 5 words.")
        print(f"Response: {response}")
    else:
        print("❌ No API key found. Please add GROQ_API_KEY to .env")