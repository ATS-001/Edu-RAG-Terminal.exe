import streamlit as st
import ui
import components

# Initialize layout configurations
st.set_page_config(page_title="EduRAG Terminal Engine", page_icon="📟", layout="wide")

# Mount standalone static style sheets
ui.load_local_css("style.css")

# Track engine timeline states
if "summary_cache" not in st.session_state:
    st.session_state.summary_cache = None
if "quiz_cache" not in st.session_state:
    st.session_state.quiz_cache = None
if "current_file" not in st.session_state:
    st.session_state.current_file = None
if "active_mode" not in st.session_state:
    st.session_state.active_mode = None

# Stream workspace frames chronologically 
components.render_header()
components.render_hotkeys()
ui.render_file_buffer_panel()
ui.render_interactive_timeline()
components.render_footer()