"""
PART 4: Image Generator
Generate images using Pollinations API - Fixed 429 error
"""

import requests
import streamlit as st
from io import BytesIO
from PIL import Image, ImageDraw
import time
from config import Config

class ImageGenerator:
    """Generate images using Pollinations API with rate limiting"""
    
    @staticmethod
    @st.cache_data(ttl=600, show_spinner=False)  # Increased cache to 10 minutes
    def generate(prompt, style="cinematic", retries=5):
        """Generate image with rate limiting and retries"""
        
        # Clean prompt for URL
        enhanced_prompt = f"{prompt}, {style} style, high quality"
        url = f"{Config.POLLINATIONS_URL}{enhanced_prompt.replace(' ', '%20')}"
        
        for attempt in range(retries):
            try:
                # Add delay between retries to avoid rate limiting
                if attempt > 0:
                    wait_time = attempt * 3  # 3, 6, 9, 12 seconds
                    st.toast(f"⏳ Waiting {wait_time}s before retry {attempt + 1}/{retries}...")
                    time.sleep(wait_time)
                
                response = requests.get(
                    url,
                    timeout=30,
                    headers={
                        'User-Agent': 'Mozilla/5.0',
                        'Accept': 'image/*'
                    }
                )
                
                # Handle different status codes
                if response.status_code == 200:
                    img = Image.open(BytesIO(response.content))
                    img.thumbnail((600, 600))
                    return img
                    
                elif response.status_code == 429:
                    st.toast(f"⚠️ Rate limited (429). Retry {attempt + 1}/{retries}...")
                    continue
                    
                else:
                    if attempt < retries - 1:
                        continue
                    else:
                        st.toast(f"⚠️ Server error: {response.status_code}")
                        return ImageGenerator.create_fallback_image(prompt)
                        
            except requests.exceptions.Timeout:
                if attempt < retries - 1:
                    continue
                else:
                    st.toast("⚠️ Timeout, using fallback image...")
                    return ImageGenerator.create_fallback_image(prompt)
                    
            except Exception as e:
                if attempt < retries - 1:
                    continue
                else:
                    st.toast(f"⚠️ Error: {str(e)[:30]}")
                    return ImageGenerator.create_fallback_image(prompt)
        
        return ImageGenerator.create_fallback_image(prompt)
    
    @staticmethod
    def create_fallback_image(prompt):
        """Create a beautiful fallback image"""
        try:
            # Create a gradient background
            img = Image.new('RGB', (600, 400), color='#1a1a2e')
            draw = ImageDraw.Draw(img)
            
            # Draw some decorative elements
            draw.rectangle([(50, 50), (550, 350)], outline='#e94560', width=3)
            
            # Add text
            draw.text((100, 150), "📖", fill='#e94560', font_size=40)
            draw.text((150, 160), "Adventure", fill='#ffffff', font_size=24)
            draw.text((150, 190), f"{prompt[:30]}...", fill='#a8a8b3', font_size=14)
            
            return img
        except:
            return None

# Test function
if __name__ == "__main__":
    print("Testing Image Generator...")
    
    for i in range(3):  # Test rate limiting
        print(f"\nTest {i+1}:")
        img = ImageGenerator.generate("A beautiful sunset", "cinematic", retries=3)
        if img:
            print("✅ Image generated!")
            img.save(f"test_image_{i}.jpg")
        else:
            print("❌ Failed")