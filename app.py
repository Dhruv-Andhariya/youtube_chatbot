import streamlit as st

from src.loader import YouTubeTranscriptLoader
from src.chunking import TextChunker
from src.embeddings import EmbeddingModel
from src.vectordb import VectorStore
from src.retriever import Retriever
from src.chatbot import YouTubeRAGChatbot

st.set_page_config(
    page_title="YouTube RAG Chatbot",
    page_icon="🎥",
    layout="wide"
)

st.title("🎥 YouTube RAG Chatbot")

youtube_url = st.text_input(
    "Enter YouTube URL"
)

if st.button("Load Video"):

    with st.spinner("Processing Video..."):

        text = YouTubeTranscriptLoader.get_transcript(youtube_url)

        documents = TextChunker().split_text(text)

        embedding_model = EmbeddingModel().get_embedding_model()

        vector_db = VectorStore(
            embedding_model
        ).create_vector_store(documents)

        retriever = Retriever(
            vector_db
        ).get_retriever()

        st.session_state.chatbot = YouTubeRAGChatbot(
            retriever
        )

    st.success("Video Loaded Successfully!")

if "chatbot" in st.session_state:

    question = st.text_input(
        "Ask a Question"
    )

    if st.button("Ask"):

        with st.spinner("Generating Answer..."):

            answer = st.session_state.chatbot.ask(question)

        st.subheader("Answer")

        st.write(answer)