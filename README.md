# 🤖 Resume Chatbot — RAG-powered AI Assistant

An AI chatbot that answers questions about a candidate's resume using RAG (Retrieval Augmented Generation).

Built as a portfolio project to demonstrate AI Engineering skills.

🔗 **Live Demo:** [Try it on HuggingFace Spaces](https://huggingface.co/spaces/mjebb21/resume-chatbot)

---

## 🧠 How it works

1. Resume is split into chunks and converted into vectors (embeddings)
2. Vectors are stored in ChromaDB (vector database)
3. User asks a question → question is converted to a vector
4. System finds the most similar chunks in ChromaDB
5. Relevant chunks + question are sent to LLM
6. LLM generates an accurate answer based on the resume

![RAG Pipeline](https://i.imgur.com/placeholder.png)

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Framework | LangChain |
| LLM | Llama 3.3 70B via Groq API |
| Vector DB | ChromaDB |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) |
| UI | Streamlit |
| Hosting | HuggingFace Spaces |

---

## 🚀 Run locally

**1. Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/resume-chatbot.git
cd resume-chatbot
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Set up environment variables**
```bash
cp .env.example .env
# Add your GROQ_API_KEY to .env
```

**4. Run the app**
```bash
streamlit run app.py
```

---

## 📁 Project Structure
resume-chatbot/
├── app.py              # Main Streamlit application
├── resume              # Candidate resume (plain text)
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
├── .gitignore          # Files to ignore in git
└── README.md           # This file

---

## 💡 Key Concepts Demonstrated

- **RAG** (Retrieval Augmented Generation)
- **Vector embeddings** and semantic search
- **Prompt engineering** with context injection
- **LLM integration** via LangChain and Groq
- **Cloud deployment** on HuggingFace Spaces

---

## 🔧 Possible Improvements

- Add PDF upload so users can upload their own resume
- Add source citations to show which part of resume was used
- Support multiple candidates
- Add conversation memory

---

*Built with Python, LangChain, and Groq — May 2026*
