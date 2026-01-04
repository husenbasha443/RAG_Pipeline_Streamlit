import streamlit as st

from loaders.pdf_loader import load_pdf
from embeddings.vector_store import create_vector_store, get_retriever

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_groq import ChatGroq
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()


st.set_page_config(page_title="Chatbot", layout="wide")

st.title(" PDF Question Answering (RAG)")
st.write("Ask questions from your PDF Document")


@st.cache_resource
def setup_rag():
    documents = load_pdf("data/sample.pdf")
    db = create_vector_store(documents)
    retriever = get_retriever(db)
    return retriever


retriever = setup_rag()

prompt = ChatPromptTemplate.from_template("""
Answer the question using ONLY the context below.
If the answer is not present, say "Not found in document".

Context:
{context}

Question:
{question}
""")

llm = init_chat_model(
    model="llama-3.1-8b-instant",
    model_provider="groq",
)
retrieval_chain = (
    {
        "context": retriever,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)

query = st.text_input(
    "Enter your Question:",
    placeholder="Type your question and press Enter...",
)

if query:
    with st.spinner("Please wait, your content is being searched…"):
        answer = retrieval_chain.invoke(query)

    st.subheader("📚 Answer from PDF Document")
    st.write(answer)
