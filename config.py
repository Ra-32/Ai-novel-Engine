"""
PART 1: Configuration
All settings in one place
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """All configuration settings"""
    
    # API Configuration
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GROQ_MODEL = os.getenv("GROQ_MODEL", "mixtral-8x7b-32768")
    GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
    
    # Story Settings
    GENRES = ["Fantasy", "Sci-Fi", "Mystery", "Horror", "Romance", "Adventure", "Cyberpunk"]
    ART_STYLES = ["cinematic", "anime", "watercolor", "oil painting", "sketch", "fantasy"]
    MAX_STORY_TURNS = 10
    
    # Generation Parameters
    TEMPERATURE = 0.7
    MAX_TOKENS = 1024
    TOP_P = 0.95
    
    # Pollinations API (Image Generation)
    POLLINATIONS_URL = "https://image.pollinations.ai/prompt/"