from src.loader import YouTubeTranscriptLoader
from src.chunking import TextChunker

url = input("Enter YouTube URL: ")

text = YouTubeTranscriptLoader.get_transcript(url)

chunker = TextChunker()

chunks = chunker.split_text(text)

print(f"\nTotal Chunks : {len(chunks)}")

print("\nFirst Chunk:\n")

print(chunks[0].page_content)