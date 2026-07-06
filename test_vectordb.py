from src.loader import YouTubeTranscriptLoader
from src.chunking import TextChunker
from src.embeddings import EmbeddingModel
from src.vectordb import VectorStore


url = input("Enter YouTube URL: ")

# Load transcript
text = YouTubeTranscriptLoader.get_transcript(url)

# Chunk
chunker = TextChunker()
documents = chunker.split_text(text)

print(f"Chunks Created : {len(documents)}")

# Embedding Model
embedding_model = EmbeddingModel().get_embedding_model()

# FAISS
vector_store = VectorStore(embedding_model)

db = vector_store.create_vector_store(documents)

print("✅ Vector DB Created")

vector_store.save_vector_store(db)

print("✅ Saved Successfully")