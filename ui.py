import streamlit as st
import os
import shutil
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from rag import generate_document_summary, generate_educational_quiz

def load_local_css(file_name="style.css"):
    # Left empty to prevent styling overrides
    pass

def render_file_buffer_panel():
    st.subheader("📁 Document Upload Buffer")
    uploaded_file = st.file_uploader("Upload a PDF document to parse into the system", type="pdf")
    
    if uploaded_file is not None:
        if st.session_state.current_file != uploaded_file.name:
            with st.spinner("Processing PDF and indexing text chunks..."):
                reader = PdfReader(uploaded_file)
                full_text = "".join([page.extract_text() or "" for page in reader.pages])
                
                chunks = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200).split_text(full_text)
                db = FAISS.from_texts(chunks, HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2"))
                
                if os.path.exists("vectorstore"):
                    shutil.rmtree("vectorstore")
                db.save_local("vectorstore")
                
                st.session_state.current_file = uploaded_file.name
                st.session_state.summary_cache = None
                st.session_state.quiz_cache = None
                st.session_state.active_mode = None
                st.rerun()

def render_interactive_timeline():
    if st.session_state.current_file:
        # Split the row into two columns for the status layout block
        stat_col, btn_col = st.columns([8, 4])
        
        with stat_col:
            st.info(f"Active Buffer Document: **{st.session_state.current_file}**")
            
        with btn_col:
            # Clear command layout button alignment
            if st.button("❌ Clear Buffer", use_container_width=True):
                st.session_state.current_file = None
                st.session_state.summary_cache = None
                st.session_state.quiz_cache = None
                st.session_state.active_mode = None
                st.rerun()
        
        st.write("### Choose Execution Task:")
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("Generate Comprehensive Study Summary"):
                st.session_state.active_mode = "summary"
                
        with col2:
            if st.button("Launch Practice Quiz Mode"):
                st.session_state.active_mode = "quiz"
                
        st.divider()

        # Summary Generation Display
        if st.session_state.active_mode == "summary":
            st.subheader("📘 Document Summary Output")
            if st.session_state.summary_cache is None:
                with st.spinner("Analyzing document layers..."):
                    st.session_state.summary_cache = generate_document_summary()
                    st.rerun()
            st.markdown(st.session_state.summary_cache)
            
        # Quiz Generation Display
        elif st.session_state.active_mode == "quiz":
            st.subheader("✏️ Practice Quiz Configuration")
            num_q = st.slider("Select Number of Questions", min_value=3, max_value=10, value=5)
            
            if st.button("Run Assessment Generator"):
                with st.spinner("Building evaluation sheet..."):
                    st.session_state.quiz_cache = generate_educational_quiz(num_q)
                    
            if st.session_state.quiz_cache:
                st.markdown(st.session_state.quiz_cache)
    else:
        st.warning("Please upload a file above to begin scanning data.")