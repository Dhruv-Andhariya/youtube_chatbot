from langchain_community.vectorstores import FAISS


class VectorStore:

    def __init__(self, embedding_model):
        self.embedding_model = embedding_model

    def create_vector_store(self, documents):
        """
        Create FAISS vector database from LangChain documents.
        """
        vector_db = FAISS.from_documents(
            documents=documents,
            embedding=self.embedding_model
        )

        return vector_db

    def save_vector_store(self, vector_db, path="faiss_index"):
        """
        Save FAISS index locally.
        """
        vector_db.save_local(path)

    def load_vector_store(self, path="faiss_index"):
        """
        Load saved FAISS index.
        """
        return FAISS.load_local(
            folder_path=path,
            embeddings=self.embedding_model,
            allow_dangerous_deserialization=True
        )