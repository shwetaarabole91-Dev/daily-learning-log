# GenAI Task 21 - LangChain Document Loaders & Text Splitters
# Name: Shweta Arabole

from langchain_community.document_loaders import TextLoader, CSVLoader, PyPDFLoader, DirectoryLoader, WebBaseLoader
from langchain_text_splitters import CharacterTextSplitter, RecursiveCharacterTextSplitter

print("--- Task 1: TextLoader ---")
docs_txt = TextLoader("data/notes.txt").load()
print(f"TXT Docs: {len(docs_txt)}")

print("\n--- Task 2: CSVLoader ---")
docs_csv = CSVLoader("data/data.csv").load()
print(f"CSV Docs: {len(docs_csv)}")

print("\n--- Task 3: PyPDFLoader ---")
docs_pdf = PyPDFLoader("data/sample.pdf").load()
print(f"PDF Docs: {len(docs_pdf)}")

print("\n--- Task 4: DirectoryLoader ---")
docs_dir = DirectoryLoader("data/", glob="**/*").load()
print(f"Directory Docs: {len(docs_dir)}")

print("\n--- Task 7 & 8: Splitters ---")
splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=20)
chunks = splitter.split_documents(docs_pdf)
print(f"PDF Chunks: {len(chunks)}")

# Task 12 - Final Pipeline
def load_and_split(path):
    if path.endswith(".txt"):
        docs = TextLoader(path).load()
    elif path.endswith(".csv"):
        docs = CSVLoader(path).load()
    elif path.endswith(".pdf"):
        docs = PyPDFLoader(path).load()
    else:
        docs = []
    
    splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=20)
    chunks = splitter.split_documents(docs)
    print(f"{path} -> Docs: {len(docs)}, Chunks: {len(chunks)}")
    return chunks

print("\n--- Final Pipeline ---")
load_and_split("data/notes.txt")
load_and_split("data/data.csv")
load_and_split("data/sample.pdf")
print("ASSIGNMENT COMPLETE!")
