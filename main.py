# Assignment 22 - Task 10: End-to-End Similarity Search Pipeline
# Name: Shweta Arabole

import os
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

# ============ SETTINGS - Change here to switch ============
EMBEDDING_BACKEND = "huggingface"  # Options: "openai" / "huggingface" / "ollama"
VECTOR_STORE = "faiss"  # Options: "faiss" / "chroma"
# ==========================================================

print(f"Embedding Backend: {EMBEDDING_BACKEND} | Vector Store: {VECTOR_STORE}\n")

# 1. Documents
raw_text = """
LangChain is a framework for building LLM applications.
Embeddings convert text into numerical vectors that capture meaning.
FAISS is a fast vector database for similarity search.
ChromaDB is a persistent vector database for RAG apps.
RAG helps LLMs answer questions using your own documents.
Vector databases are required to store and search embeddings quickly.
"""
docs = [Document(page_content=raw_text)]

# 2. Splitter
splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
chunks = splitter.split_documents(docs)
print(f"1. Documents -> Splitter: {len(chunks)} chunks created")

# 3. Embeddings - Switchable Backend
if EMBEDDING_BACKEND == "openai":
    from langchain_openai import OpenAIEmbeddings
    embeddings = OpenAIEmbeddings(api_key=os.getenv("OPENAI_API_KEY"))
elif EMBEDDING_BACKEND == "ollama":
    from langchain_ollama import OllamaEmbeddings
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
else:
    from langchain_huggingface import HuggingFaceEmbeddings
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

print(f"2. Embeddings: Using {EMBEDDING_BACKEND}")

# 4. Vector Store - Switchable
if VECTOR_STORE == "faiss":
    from langchain_community.vectorstores import FAISS
    db = FAISS.from_documents(chunks, embeddings)
else:
    from langchain_chroma import Chroma
    db = Chroma.from_documents(chunks, embeddings, persist_directory="./chroma_db_task10")

print(f"3. Vector Store: Stored in {VECTOR_STORE}")

# 5. Similarity Search
query = "What is RAG?"
results = db.similarity_search(query, k=2)
print(f"\n4. Similarity Search for: '{query}'")
for i, r in enumerate(results, 1):
    print(f"{i}. {r.page_content.strip()}")

print("\nTask 10 Complete! End-to-End Pipeline Works!")