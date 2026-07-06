from src.prompt import PromptBuilder

prompt = PromptBuilder.get_prompt()

formatted_prompt = prompt.invoke(
    {
        "context": "RAG stands for Retrieval Augmented Generation.",
        "question": "What is RAG?"
    }
)

print(formatted_prompt)