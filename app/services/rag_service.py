import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

CHROMA_DIR = "./chroma_db"
DOCS_DIR = "./docs"

# Usando modelo leve e gratuito da HuggingFace
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def get_vector_db():
    return Chroma(persist_directory=CHROMA_DIR, embedding_function=embeddings)

def index_documents():
    """Lê .md locais, faz chunking e indexa no ChromaDB."""
    texts = []
    for filename in os.listdir(DOCS_DIR):
        if filename.endswith(".md"):
            with open(os.path.join(DOCS_DIR, filename), "r", encoding="utf-8") as f:
                texts.append(f.read())
    
    if not texts:
        return 0

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.create_documents(texts)
    
    db = get_vector_db()
    db.add_documents(chunks)
    return len(chunks)

def semantic_search(query: str, top_k: int = 2) -> list[str]:
    """Busca os documentos mais relevantes."""
    db = get_vector_db()
    results = db.similarity_search(query, k=top_k)
    return [doc.page_content for doc in results]