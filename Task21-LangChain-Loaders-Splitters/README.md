# GenAI Task 21 - LangChain Document Loaders & Text Splitters
**Name:** Shweta Arabole

## Objective
LangChain madhun TXT, CSV, PDF, Website madhun documents load karne aani tyanna chunks madhe split karne.

## How to Run
pip install langchain langchain-community pypdf
python main.py

## Final Output
data/notes.txt -> Docs: 1, Chunks: 1
data/data.csv -> Docs: 2, Chunks: 2
data/sample.pdf -> Docs: 1, Chunks: 2
ASSIGNMENT COMPLETE!

## Key Learnings
1. Loader = Data aanne, Splitter = Data todne
2. CSV madhe Row = Document, PDF madhe Page = Document
3. Recursive Splitter RAG sathi BEST ahe
4. Chunk Overlap mule context tutat nahi
