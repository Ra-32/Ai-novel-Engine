"""
PART 5: TTS Generator
Generate Text-to-Speech audio using gTTS
"""

import tempfile
import os
import re
import time
import streamlit as st
from gtts import gTTS

class TTSGenerator:
    """Generate Text-to-Speech audio using gTTS"""
    
    @staticmethod
    def generate(text, retries=2):
        """Convert text to speech"""
        # Clean text for TTS
        clean_text = re.sub(r'[^\w\s.,!?\'"]', '', text)
        clean_text = re.sub(r'\s+', ' ', clean_text).strip()
        
        if not clean_text:
            st.toast("⚠️ No text for narration")
            return None
        
        for attempt in range(retries):
            try:
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix='.mp3',
                    prefix=f'story_{int(time.time())}_'
                ) as tmp_file:
                    tts = gTTS(text=clean_text, lang='en', slow=False)
                    tts.save(tmp_file.name)
                    return tmp_file.name
                    
            except Exception:
                if attempt < retries - 1:
                    st.toast(f"🔄 Audio retry {attempt + 1}/{retries}...")
                    time.sleep(1)
                    continue
                else:
                    st.toast("⚠️ Audio generation failed...")
                    return None
        
        return None
    
    @staticmethod
    def cleanup_audio(file_path):
        """Delete temporary audio file"""
        try:
            if file_path and os.path.exists(file_path):
                os.unlink(file_path)
                return True
        except Exception:
            pass
        return False

# Test the TTS generator
if __name__ == "__main__":
    print("Testing TTS Generator...")
    audio_path = TTSGenerator.generate("This is a test narration for the visual novel engine.")
    
    if audio_path:
        print(f"✅ Audio generated successfully!")
        print(f"File: {audio_path}")
        print(f"File exists: {os.path.exists(audio_path)}")
        print(f"File size: {os.path.getsize(audio_path)} bytes")
    else:
        print("❌ Audio generation failed")