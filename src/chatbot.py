import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq

from src.prompt import PromptBuilder

load_dotenv()


class YouTubeRAGChatbot:

    def __init__(self, retriever):

        self.retriever = retriever

        self.prompt = PromptBuilder.get_prompt()

        self.llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            api_key=os.getenv("GROQ_API_KEY"),
            temperature=0.2,
        )

    def ask(self, question: str):

        # Retrieve relevant documents
        docs = self.retriever.invoke(question)

        # Combine retrieved context
        context = "\n\n".join(
            doc.page_content for doc in docs
        )

        # Build prompt
        prompt = self.prompt.invoke(
            {
                "context": context,
                "question": question
            }
        )

        # LLM Call
        response = self.llm.invoke(prompt.messages)

        return response.content