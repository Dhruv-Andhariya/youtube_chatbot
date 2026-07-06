from youtube_transcript_api import YouTubeTranscriptApi

api = YouTubeTranscriptApi()

transcript = api.fetch("BBAyRBTfsOU", languages=["hi"])

for chunk in transcript[:5]:
    print(chunk.text)