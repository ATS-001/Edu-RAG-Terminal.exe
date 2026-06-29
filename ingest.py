import os
from utils import load_documents, split_documents
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

def main():
    print("🚀 Starting the Data Vectorization Pipeline...")
    
    # 1. Load the PDFs from the data folder
    documents = load_documents("data")
    if not documents:
        print("❌ Pipeline Stopped: Please make sure you have at least one PDF in your 'data/' folder!")
        return

    # 2. Break down the documents into overlapping chunks
    print(f"⚡ Total pages extracted: {len(documents)}. Splitting text into chunks...")
    chunks = split_documents(documents)
    print(f"✂️ Total text chunks created: {len(chunks)}")
    
    # 3. Initialize the embedding model (runs completely local on your computer)
    print("🧠 Initializing HuggingFace Embedding Model (all-MiniLM-L6-v2)...")
    embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    # 4. Generate the FAISS vector database index and save it locally
    print("💾 Building local FAISS structural catalog vector database...")
    db = FAISS.from_documents(chunks, embedding_model)
    db.save_local("vectorstore")
    
    print("\n✅ Success! Your 'vectorstore/' database files have been generated.")

if __name__ == "__main__":
    main()