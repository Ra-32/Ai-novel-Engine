"""
PART 8: Main Application
Entry point for the Visual Novel Engine
"""

import streamlit as st
from config import Config
from ui_components import UIComponents


def initialize_session_state():
    """Initialize all session state variables"""
    defaults = {
        "story_started": False,
        "genre": "Fantasy",
        "art_style": "cinematic",
        "story_history": [],
        "story_manager": None,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def main():
    """Main application entry point"""

    # Page configuration
    st.set_page_config(
        page_title="AI Visual Novel Engine",
        page_icon="📖",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Initialize session state
    initialize_session_state()

    # Apply custom CSS
    UIComponents.apply_custom_css()

    # Check API key
    if not Config.GROQ_API_KEY:
        st.error("⚠️ GROQ_API_KEY not found in .env file")
        st.info(
            """
Please create a `.env` file with:

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b

Get your API key from:
https://console.groq.com/keys
"""
        )
        st.stop()

    # Title
    st.title("📖 AI Visual Novel Engine")
    st.markdown("*A Choose Your Own Adventure Experience*")
    st.divider()

    # Sidebar
    UIComponents.render_sidebar()

    # Main Content
    if st.session_state.story_started and st.session_state.story_history:

        # Display story history
        UIComponents.render_story_history()

        # Get current story
        current_story = st.session_state.story_history[-1]["story"]

        # Display choices
        UIComponents.render_choices(
            current_story.get("options", []),
            current_story.get("game_over", False),
        )

    else:
        UIComponents.render_welcome()


if __name__ == "__main__":
    main()