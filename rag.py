import os
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def get_vectorstore():
    if not os.path.exists("vectorstore"):
        raise FileNotFoundError("Vector store database not found. Please run ingest.py first!")
    return FAISS.load_local(
        "vectorstore", 
        embedding_model, 
        allow_dangerous_deserialization=True
    )

llm = ChatGroq(
    model="llama-3.3-70b-versatile", 
    temperature=0.2,
    groq_api_key = os.getenv("GROQ_API_KEY")
)

def generate_document_summary():
    db = get_vectorstore()
    retriever = db.as_retriever(search_kwargs={"k": 6})
    docs = retriever.invoke("Provide a summary of the core concepts, terms, and data points.")
    context_text = "\n\n".join([d.page_content for d in docs])
    
    summary_prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "You are an expert Educational Summarizer.\n"
            "Using the provided reference materials, generate a comprehensive study guide summary.\n"
            "Structure your output strictly using Markdown headings and bullets:\n"
            "- # Document Executive Summary\n"
            "- ## Core Concepts & Key Theories\n"
            "- ## Essential Terminology Glossaries\n"
            "- ## Critical Takeaways\n\n"
            "Context Material:\n{context}"
        ))
    ])
    
    chain = summary_prompt | llm
    response = chain.invoke({"context": context_text})
    return response.content

def generate_educational_quiz(num_questions=5):
    db = get_vectorstore()
    retriever = db.as_retriever(search_kwargs={"k": 8})
    docs = retriever.invoke("Extract key facts, formulas, and definitions for test creation.")
    context_text = "\n\n".join([d.page_content for d in docs])
    
    quiz_prompt = ChatPromptTemplate.from_messages([
        ("system", (
            "You are an Academic Examination Designer.\n"
            f"Based strictly on the source material, generate exactly {num_questions} multiple-choice questions.\n\n"
            "CRITICAL STYLING AND FORMAT RULES:\n"
            "You must separate every single option and line with a clean markdown line break so it lists vertically.\n"
            "Format your entire response exactly like the block layout below:\n\n"
            "### **Q1: [Question Text Here]**\n"
            "- **A)** [Option A]\n"
            "- **B)** [Option B]\n"
            "- **C)** [Option C]\n"
            "- **D)** [Option D]\n\n"
            "*Correct Answer:* **[Letter]**\n\n"
            "---  \n\n"
            "Make sure there are two full empty lines and a horizontal divider (---) between each question block.\n\n"
            "Context Material:\n{context}"
        ))
    ])
    
    chain = quiz_prompt | llm
    response = chain.invoke({"context": context_text})
    return response.content
