"""
PART 6: Story Manager
Manages story flow, state, and media generation
"""

import streamlit as st
from datetime import datetime
from config import Config
from groq_client import GroqClient
from json_parser import JSONParser
from image_generator import ImageGenerator
from tts_generator import TTSGenerator

class StoryManager:
    """Manages story flow, state, and media generation"""
    
    def __init__(self):
        """Initialize story manager with Groq client"""
        self.client = GroqClient()
        self.story_turn = 0
        self.max_turns = Config.MAX_STORY_TURNS
        self.history = []
    
    def create_system_prompt(self, genre, art_style):
        """Create the initial system prompt for the AI"""
        return f"""You are an AI Visual Novel Director. Create an immersive {genre} story.

CRITICAL: You MUST respond with ONLY valid JSON. No other text.

Format:
{{
    "story_text": "A compelling narrative paragraph (2-3 sentences)",
    "image_prompt": "Detailed visual description (max 15 words, {art_style} style)",
    "options": ["Choice 1", "Choice 2", "Choice 3"]
}}

Rules:
- Make it engaging and immersive
- Use {art_style} visual style
- Each choice should lead to different outcomes
- After 5-6 interactions, include "The End" in options

Begin the story now:"""
    
    def start_story(self, genre, art_style):
        """Start a new story"""
        self.story_turn = 0
        self.history = []
        
        system_prompt = self.create_system_prompt(genre, art_style)
        response = self.client.start_new_chat(system_prompt)
        
        if response:
            return self.process_response(response)
        return None
    
    def continue_story(self, choice):
        """Continue story with user choice"""
        self.story_turn += 1
        
        if self.story_turn >= self.max_turns:
            message = f"The player chooses: {choice}. The story must conclude now. Include 'The End' in options."
        else:
            message = f"The player chooses: {choice}. Continue the story."
        
        response = self.client.send_message(message)
        
        if response:
            result = self.process_response(response)
            if not result:
                st.toast("🔄 Asking AI to correct format...")
                retry_response = self.client.get_retry_response("Invalid JSON format")
                if retry_response:
                    result = self.process_response(retry_response)
            return result
        
        return None
    
    def process_response(self, text):
        """Process AI response and generate all media"""
        data = JSONParser.parse(text)
        
        if not data:
            return JSONParser.create_fallback_response()
        
        # Generate image with better error handling
        image = ImageGenerator.generate(
            data['image_prompt'],
            style=st.session_state.get('art_style', 'cinematic')
        )
        
        # If image is None, create fallback
        if image is None:
            image = ImageGenerator.create_fallback_image(data['image_prompt'])
        
        data['image'] = image
        
        # Generate audio
        data['audio_file'] = TTSGenerator.generate(data['story_text'])
        
        # Check for game over
        data['game_over'] = any("end" in opt.lower() for opt in data['options'])
        data['timestamp'] = datetime.now().strftime("%H:%M:%S")
        
        return data