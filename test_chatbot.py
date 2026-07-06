from src.loader import YouTubeTranscriptLoader
from src.chunking import TextChunker
from src.embeddings import EmbeddingModel
from src.vectordb import VectorStore
from src.retriever import Retriever
from src.chatbot import YouTubeRAGChatbot

url = input("Enter YouTube URL: ")

text = YouTubeTranscriptLoader.get_transcript(url)

documents = TextChunker().split_text(text)

embedding_model = EmbeddingModel().get_embedding_model()

vector_db = VectorStore(embedding_model).create_vector_store(documents)

retriever = Retriever(vector_db).get_retriever()

chatbot = YouTubeRAGChatbot(retriever)

while True:

    question = input("\nAsk Question (type 'exit' to quit): ")

    if question.lower() == "exit":
        break

    answer = chatbot.ask(question)

    print("\nAnswer:\n")
    print(answer)