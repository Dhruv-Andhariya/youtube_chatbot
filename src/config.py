import os
from dotenv import load_dotenv

load_dotenv()

# API Keys
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Embedding Model
EMBEDDING_MODEL = "models/gemini-embedding-001"

# LLM
LLM_MODEL = "llama-3.3-70b-versatile"

# Chunking
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Retriever
TOP_K = 4

# FAISS
FAISS_PATH = "faiss_index"