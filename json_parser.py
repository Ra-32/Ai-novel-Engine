"""
PART 3: JSON Parser
Parse and validate JSON from AI responses
"""

import json
import re
import streamlit as st

class JSONParser:
    """Parse and validate JSON from AI responses"""
    
    @staticmethod
    def parse(text):
        """Parse JSON from response text"""
        try:
            # Clean the text
            clean_text = text.strip()
            
            # Remove markdown code blocks
            if '```json' in clean_text:
                clean_text = clean_text.split('```json')[1].split('```')[0].strip()
            elif '```' in clean_text:
                clean_text = clean_text.split('```')[1].split('```')[0].strip()
            
            # Try to find JSON object using regex
            json_match = re.search(r'\{.*\}', clean_text, re.DOTALL)
            if json_match:
                clean_text = json_match.group()
            
            # Parse JSON
            data = json.loads(clean_text)
            
            # Validate required keys
            required_keys = ['story_text', 'image_prompt', 'options']
            if not all(key in data for key in required_keys):
                st.toast("⚠️ Missing required keys in response")
                return None
            
            # Validate options
            if not isinstance(data['options'], list):
                st.toast("⚠️ 'options' must be a list")
                return None
            
            if len(data['options']) < 2:
                st.toast("⚠️ Need at least 2 choices")
                return None
            
            return data
            
        except json.JSONDecodeError as e:
            st.toast(f"⚠️ JSON parsing error: {str(e)[:50]}...")
            return None
        except Exception as e:
            st.toast(f"⚠️ Unexpected error: {str(e)[:50]}...")
            return None
    
    @staticmethod
    def create_fallback_response():
        """Create fallback response if parsing fails"""
        return {
            "story_text": "The adventure continues through misty paths...",
            "image_prompt": "Mysterious foggy forest path",
            "options": ["Continue forward", "Explore side path", "Rest"],
            "game_over": False
        }

# Test the parser
if __name__ == "__main__":
    print("Testing JSON Parser...")
    
    test_json = """
    {
        "story_text": "You stand at the castle gates.",
        "image_prompt": "Ancient castle with dark clouds",
        "options": ["Enter the castle", "Walk away", "Look for another way"]
    }
    """
    
    result = JSONParser.parse(test_json)
    if result:
        print("✅ Parser working!")
        print(f"Story: {result['story_text']}")
        print(f"Options: {result['options']}")
    else:
        print("❌ Parser failed")