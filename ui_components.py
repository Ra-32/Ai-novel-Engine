"""
PART 7: UI Components
All Streamlit UI rendering functions
"""

import streamlit as st
import os
from config import Config
from story_manager import StoryManager
from tts_generator import TTSGenerator

class UIComponents:
    """All Streamlit UI rendering functions"""
    
    @staticmethod
    def apply_custom_css():
        """Apply custom CSS styling"""
        st.markdown("""
            <style>
            .stButton > button {
                width: 100%;
                margin: 5px 0;
                padding: 12px 20px;
                font-size: 16px;
                font-weight: 500;
                border-radius: 10px;
                background: linear-gradient(135deg, #FF6B6B 0%, #ee5a24 100%);
                color: white;
                border: none;
                transition: all 0.3s ease;
            }
            .stButton > button:hover {
                transform: translateY(-2px);
                box-shadow: 0 4px 12px rgba(238, 90, 36, 0.4);
            }
            .story-container {
                background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
                padding: 25px;
                border-radius: 15px;
                margin: 15px 0;
                border-left: 5px solid #FF6B6B;
            }
            .choice-container {
                margin: 20px 0;
                padding: 20px;
                background: white;
                border-radius: 12px;
                box-shadow: 0 2px 12px rgba(0,0,0,0.08);
            }
            .image-status {
                font-size: 12px;
                color: #888;
                text-align: center;
                margin: 5px 0;
            }
            </style>
        """, unsafe_allow_html=True)
    
    @staticmethod
    def render_sidebar():
        """Render sidebar with settings"""
        with st.sidebar:
            st.markdown("### 🎮 Story Settings")
            st.divider()
            
            genre = st.selectbox("📚 Story Genre", Config.GENRES, key="genre_select")
            st.session_state.genre = genre
            
            art_style = st.selectbox("🎨 Art Style", Config.ART_STYLES, key="art_style_select")
            st.session_state.art_style = art_style
            
            st.divider()
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("🚀 Start Story", type="primary", use_container_width=True):
                    UIComponents.start_new_story()
            with col2:
                if st.button("🔄 Reset", use_container_width=True):
                    UIComponents.reset_story()
            
            st.divider()
            
            if 'story_history' in st.session_state and st.session_state.story_history:
                st.info(f"📊 Chapters: {len(st.session_state.story_history)}")
            
            st.divider()
            st.caption("🏫 MirAI School of Technology")
            st.caption("💻 Virtual Summer Internship 2026")
    
    @staticmethod
    def start_new_story():
        """Start a new story"""
        if not Config.GROQ_API_KEY:
            st.error("⚠️ GROQ_API_KEY not found in .env file")
            return
        
        with st.spinner("🌟 Generating your adventure..."):
            manager = StoryManager()
            result = manager.start_story(
                st.session_state.get('genre', 'Fantasy'),
                st.session_state.get('art_style', 'cinematic')
            )
            if result:
                st.session_state.story_history = [{'story': result}]
                st.session_state.story_manager = manager
                st.session_state.story_started = True
                st.rerun()
            else:
                st.error("❌ Failed to start story.")
    
    @staticmethod
    def reset_story():
        """Reset the entire story"""
        if 'story_history' in st.session_state:
            for entry in st.session_state.story_history:
                if 'story' in entry and 'audio_file' in entry['story']:
                    TTSGenerator.cleanup_audio(entry['story']['audio_file'])
        st.session_state.story_history = []
        st.session_state.story_manager = None
        st.session_state.story_started = False
        st.rerun()
    
    @staticmethod
    def render_story_history():
        """Render the full story history"""
        if 'story_history' not in st.session_state:
            return
        
        for idx, entry in enumerate(st.session_state.story_history):
            story = entry.get('story', {})
            
            if idx > 0 and 'choice' in entry:
                st.info(f"🗣️ You chose: {entry['choice']}")
            
            with st.container():
                st.markdown('<div class="story-container">', unsafe_allow_html=True)
                st.write(f"**Chapter {idx + 1}**")
                st.write(story.get('story_text', ''))
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Show image with status
                if story.get('image'):
                    col1, col2, col3 = st.columns([1, 2, 1])
                    with col2:
                        st.image(story['image'], width=500)
                        st.markdown('<p class="image-status">🎨 AI Generated Scene</p>', unsafe_allow_html=True)
                
                if idx == len(st.session_state.story_history) - 1:
                    if story.get('audio_file') and os.path.exists(story['audio_file']):
                        with st.expander("🔊 Play Narration", expanded=False):
                            st.audio(story['audio_file'], format='audio/mp3')
                st.divider()
    
    @staticmethod
    def render_choices(choices, game_over=False):
        """Render dynamic choice buttons"""
        if game_over:
            st.success("🎉 The End! Thank you for playing!")
            if st.button("🔄 Start New Adventure", type="primary"):
                UIComponents.reset_story()
            return
        
        st.markdown("### 🎯 Choose Your Path")
        st.markdown('<div class="choice-container">', unsafe_allow_html=True)
        
        num_choices = len(choices)
        cols = st.columns(min(num_choices, 3))
        
        for idx, choice in enumerate(choices):
            col_idx = idx % len(cols)
            with cols[col_idx]:
                if st.button(f"➡️ {choice}", key=f"choice_{idx}", use_container_width=True):
                    manager = st.session_state.get('story_manager')
                    if manager:
                        with st.spinner("⚡ Generating next chapter..."):
                            result = manager.continue_story(choice)
                            if result:
                                st.session_state.story_history[-1]['choice'] = choice
                                st.session_state.story_history.append({'story': result})
                                st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    @staticmethod
    def render_welcome():
        """Render welcome screen"""
        st.markdown("""
        ### 🌟 Welcome to the AI Visual Novel Engine!
        
        This interactive experience combines:
        - 🧠 **AI-Generated Stories** 
        - 🎨 **Dynamic Visuals** 
        - 🔊 **Text-to-Speech** narration
        - 🎯 **Branching Narratives** with choices
        
        **To begin:**
        1. Select genre and art style from sidebar
        2. Click "Start Story"
        3. Make choices to shape your adventure!
        """)
        
        st.info("💡 Each choice leads to a different path!")