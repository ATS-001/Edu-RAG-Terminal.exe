# 📟 EduRAG Terminal Engine
# *aka* Edu-RAG-Terminal.exe

An efficient, modular Retrieval-Augmented Generation (RAG) dashboard designed to parse dense PDF documents, index text segments into a local vector storage unit, and generate contextual study summaries and interactive evaluation quizzes seamlessly.

🚀 **Live Demo:** [Launch App on Streamlit Community Cloud](https://edu-rag-terminalexe-ats001.streamlit.app/) 

---

## 📅 Workshop Context

* **Event:** Day 3 of Projectathon conducted by μLearn LBSITW (26th June 2026)
* **Presented by:** Darshana D Devi, AI & ML IG LEAD, µLearn LBSITW
* **Focus:** Deep dive into Retrieval-Augmented Generation (RAG), text splitting chunk optimizations, local vector database processing, and Groq LLM API architectures.

---

## ✨ Features
* **Modular Codebase:** Clean separation of concerns with isolated modules handling backend generation (`rag.py`), user interface configuration (`ui.py`), and landing components (`components.py`).
* **Local Context Indexing:** Utilizes HuggingFace's `all-MiniLM-L6-v2` transformer pipelines to vectorize data and index them inside a local **FAISS** structural framework.
* **Ultra-Low Latency Inference:** Leverages **Llama 3.3 70B** through the Groq hardware acceleration cloud to deliver split-second synthesis and educational generation.
* **Synchronized State Machine:** Features an explicit, one-click `❌ Clear Buffer` control panel that purges caching variables instantly to eliminate stale memory or interface breakage.

---

## 🛠️ Architecture & Tech Stack

* **Frontend Framework:** Streamlit (Python-driven reactive web UI)
* **Vector Database & Indexes:** FAISS (Facebook AI Similarity Search)
* **Embedding Pipelines:** LangChain & HuggingFace Transformers (`all-MiniLM-L6-v2`)
* **LLM Engine Architecture:** Llama 3.3 70B via Groq API
* **Document Parsing Toolkit:** PyPDF & LangChain Text Splitters
* **Repository Architecture:** GitHub Cloud Ecosystem

---

## 🚀 Local Setup & Installation

If you want to run this application locally on your machine, follow these steps:

### 1. Clone the Repository

```bash
git clone [https://github.com/ats-001/Educational-RAG-App.git](https://github.com/ats-001/Educational-RAG-App.git)
cd Educational-RAG-App
```

### 2. Install System Dependencies
Ensure you have Python installed, then run the pip installation wrapper:

```
pip install -r requirements.txt
```

### 3. Configure Local Environment Secrets
Create a hidden file named .env in the root folder of your project to store local session variables securely:

```
GROQ_API_KEY = "your_actual_groq_api_key_here"
```

### 4. Execute the Application

```
streamlit run app.py
```

---

## 🔮 Acknowledgments
Special thanks to Darshana D Devi ([LinkedIn Profile](https://www.linkedin.com/in/darshana-d-devi-1b1094326/)) for providing the foundational dataset structural guidelines and the hands-on workshop instruction regarding Roboflow integration that enabled this end-to-end model training and application deployment.

---

### 👨‍💻 Developer Profile
* **Name:** Aaron Thalakkottor Sooraj
* **Degree:** B.Tech in Computer Science Engineering (CSE)
* **Institution:** Vidya Academy of Science and Technology, Thrissur

---

### 📜 License
```text
COPYRIGHT © Since 2023 ATS-PDZ - ALL RIGHTS RESERVED.
```
