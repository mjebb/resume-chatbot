import streamlit as st
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()
os.chdir(os.path.dirname(os.path.abspath(__file__)))

st.set_page_config(
    page_title="Max Mustermann — AI Resume Bot",
    page_icon="🤖"
)

st.title("🤖 Max Mustermann — Resume Chatbot")
st.markdown("Ask me anything about Max's experience, skills and projects.")
st.divider()

@st.cache_resource
def load_bot():
    embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

    # Build vector DB from resume if it doesn't exist yet
    if not os.path.exists("./chroma_db"):
        from langchain_text_splitters import RecursiveCharacterTextSplitter

        with open("resume", "r", encoding="utf-8") as f:
            resume_text = f.read()

        # Chunk with overlap to preserve context at boundaries
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=100
        )
        chunks = splitter.split_text(resume_text)

        vectordb = Chroma.from_texts(
            texts=chunks,
            embedding=embeddings,
            persist_directory="./chroma_db"
        )
    else:
        vectordb = Chroma(
            persist_directory="./chroma_db",
            embedding_function=embeddings
        )

    # Low temperature for factual, consistent answers
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.1
    )
    return vectordb, llm

vectordb, llm = load_bot()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if question := st.chat_input("Ask about Max..."):

    with st.chat_message("user"):
        st.write(question)
    st.session_state.messages.append({"role": "user", "content": question})

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            # Retrieve top 6 most relevant resume chunks
            relevant_chunks = vectordb.similarity_search(question, k=6)
            context = "\n".join([chunk.page_content for chunk in relevant_chunks])

            prompt = f"""You are an HR assistant. Answer questions about the candidate
based on their resume only. Stick to the facts, nothing extra.
If asked about experience — sum up ALL positions where the skill was used.
Keep answers short — maximum 3 sentences.

Resume:
{context}

Question: {question}
Answer:"""

            response = llm.invoke(prompt)
            answer = response.content
            st.write(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})