````md
# 📄 Multi-PDF RAG Chatbot using LangChain & Streamlit

This project is a **Retrieval-Augmented Generation (RAG)** application that allows users to **upload multiple PDF files** and ask questions based on their content.  
It uses **LangChain (LCEL – latest approach)**, **FAISS vector database**, and **Streamlit** for the user interface.

---

## 🚀 Features

- ✅ Upload **multiple PDF files**
- ✅ Semantic search using **FAISS**
- ✅ Context-aware answers using **LLM**
- ✅ Uses **latest LangChain LCEL (Runnable-based)** approach
- ✅ Streamlit-based interactive UI
- ✅ Works with **Groq (LLaMA 3)** or **OpenAI**
- ✅ Clean, modular project structure

---

## 🧠 How It Works (High-Level Flow)

```text
PDF Upload
   ↓
Text Extraction
   ↓
Text Chunking
   ↓
Embeddings Generation
   ↓
FAISS Vector Store
   ↓
Retriever
   ↓
LLM Answer (RAG)
````

---

## 📁 Project Structure

```text
project/
│── data/
│   └── sample.pdf
│
│── loaders/
│   └── pdf_loader.py       
│
│── embeddings/
│   └── vector_store.py    
│
│── app.py                 
│── .env                    
│── README.md
```

---


---

## 🔑 Environment Variables

Create a `.env` file in the project root.

### For **Groq (Recommended – Free & Fast)**

```env
GROQ_API_KEY=your_groq_api_key
```

## ▶️ How to Run the Application

1️⃣ Activate virtual environment

```bash
source .venv/bin/activate   # Linux / Mac
.venv\Scripts\activate      # Windows
```

2️⃣ Start Streamlit app

```bash
streamlit run app.py
```

3️⃣ Open browser

```text
http://localhost:8501
```



## 🧠 Technologies Used

* **LangChain (LCEL)**
* **FAISS**
* **Streamlit**
* **SentenceTransformers**
* **Groq (LLaMA 3) / OpenAI**
* **Python**

---

## 👨‍💻 Author

**Husen Basha**

---



