import streamlit as st

def render_header():
    # Inject CSS to completely hide the top utility navigation / decoration bar
    st.markdown(
        """
        <style>
            #MainMenu {visibility: hidden;}
            header {visibility: hidden;}
            .stAppDeployButton {display: none;}
            /* Reduces empty spacing left behind by the hidden header */
            .block-container {padding-top: 2rem;} 
        </style>
        """,
        unsafe_allow_html=True
    )
    
    st.title("📟 EduRAG Terminal Dashboard")
    st.caption("Universal Document Parsing & Evaluation Engine")
    st.divider()

def render_hotkeys():
    col1, col2 = st.columns(2)
    
    with col1:
        with st.expander("ℹ️ System Configuration", expanded=False):
            st.write("**Architecture:** Retrieval-Augmented Generation (RAG)")
            st.write("**LLM Hub:** Llama 3.3 70B via Groq pipeline")
            st.write("**Vector Space:** Local FAISS Database")
            
    with col2:
        with st.expander("🛠️ Credits Registry", expanded=False):
            st.write("**Creator / Engineer:** Aaron Thalakkottor Sooraj")
            st.link_button("📂 ER_T Repo", url="https://github.com/ATS-001/Edu-RAG-Terminal.exe")
            st.write("**Project Baseline:** Day 3 of Projectathon conducted by μLearn LBSITW, AI x DS (26th June 2026)")
            st.write("**Presented By:** Darshana D Devi, AI & ML IG LEAD, µLearn LBSITW")

def render_footer():
    st.divider()
    st.caption("Developed by Aaron Thalakkottor Sooraj | Designed & Developed by ATS_PDZ | © 2026")
