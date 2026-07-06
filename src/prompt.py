from langchain_core.prompts import ChatPromptTemplate


class PromptBuilder:
    """
    Creates the prompt template for the RAG chatbot.
    """

    @staticmethod
    def get_prompt():

        template = """
You are an AI assistant that answers questions ONLY from the provided YouTube transcript context.

Instructions:
- Answer only using the provided context.
- If the answer is not available in the context, say:
  "I couldn't find the answer in the provided transcript."
- Keep the answer clear and concise.
- Do not make up information.

Context:
{context}

Question:
{question}

Answer:
"""

        return ChatPromptTemplate.from_template(template)