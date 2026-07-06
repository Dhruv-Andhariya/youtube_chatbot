import re
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import NoTranscriptFound


class YouTubeTranscriptLoader:

    @staticmethod
    def extract_video_id(url: str) -> str:
        patterns = [
            r"(?:v=)([a-zA-Z0-9_-]{11})",
            r"(?:youtu\.be/)([a-zA-Z0-9_-]{11})",
            r"(?:embed/)([a-zA-Z0-9_-]{11})",
        ]

        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)

        raise ValueError("Invalid YouTube URL")

    @staticmethod
    def get_transcript(url: str) -> str:

        video_id = YouTubeTranscriptLoader.extract_video_id(url)

        api = YouTubeTranscriptApi()

        # Try English first
        try:
            transcript = api.fetch(video_id, languages=["en"])
        except NoTranscriptFound:
            # Fallback to Hindi
            transcript = api.fetch(video_id, languages=["hi"])

        text = " ".join(chunk.text for chunk in transcript)

        return text