import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

def load_documents(folder_path="data"):
    """Reads all target PDF study materials from the local folder."""
    documents = []
    
    # Check if folder exists just in case
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"📁 Created '{folder_path}' directory. Add your study PDFs here!")
        return []
        
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            file_path = os.path.join(folder_path, file)
            print(f"📖 Reading document: {file}")
            try:
                loader = PyPDFLoader(file_path)
                pages = loader.load()
                # Attach the source filename to each page's metadata
                for page in pages:
                    page.metadata["source"] = file
                documents.extend(pages)
            except Exception as e:
                print(f"⚠️ Error reading {file}: {str(e)}")
                
    return documents

def split_documents(documents):
    """
    Slices raw text blocks into semantic, overlapping chunks.
    Using chunk_size=1000 with a 200-character overlap to keep sentences intact.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    return splitter.split_documents(documents)