from src.loader import YouTubeTranscriptLoader
from src.chunking import TextChunker
from src.embeddings import EmbeddingModel
from src.vectordb import VectorStore
from src.retriever import Retriever

url = input("Enter YouTube URL: ")

# Load transcript
text = YouTubeTranscriptLoader.get_transcript(url)

# Chunk
documents = TextChunker().split_text(text)

# Embeddings
embedding_model = EmbeddingModel().get_embedding_model()

# Vector DB
vector_db = VectorStore(embedding_model).create_vector_store(documents)

# Retriever
retriever = Retriever(vector_db).get_retriever()

question = input("\nAsk your question: ")

results = retriever.invoke(question)

print(f"\nRetrieved {len(results)} chunks:\n")

for i, doc in enumerate(results, 1):
    print(f"\n----- Chunk {i} -----")
    print(doc.page_content[:300])