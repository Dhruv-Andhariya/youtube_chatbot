class Retriever:

    def __init__(self, vector_store):
        self.vector_store = vector_store

    def get_retriever(self, k: int = 4):
        """
        Returns a retriever configured for similarity search.
        """
        return self.vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": k}
        )