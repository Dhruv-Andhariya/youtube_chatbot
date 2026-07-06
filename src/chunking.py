from langchain_text_splitters import RecursiveCharacterTextSplitter


class TextChunker:
    """
    Handles transcript chunking for RAG.
    """

    def __init__(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def split_text(self, text: str):
        """
        Split transcript into chunks.
        """

        chunks = self.text_splitter.create_documents([text])

        return chunks