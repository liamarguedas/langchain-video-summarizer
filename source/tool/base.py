from langchain.tools import tool
from dotenv import load_dotenv
from .util import extract_video_id
import os, requests

load_dotenv()


@tool
def get_video_transcription(url: str):
    """
    Tool that recieves a youtube URL
    and returns the transcription of the video
    Args:
        url: str,  the url of the video passed by the user.
    Returns:
        dict: {
            video_id: str,
            language: str,
            transcript: [
                {
                    text:str,
                    start: float,
                    duration: float
                }
            ]
        }
    """

    VIDEO_ID = extract_video_id(url)

    if VIDEO_ID:

        API_KEY = os.getenv("TRANSCRIPT_API_KEY")

        url = "https://transcriptapi.com/api/v2/youtube/transcript"

        params = {"video_url": VIDEO_ID}
        headers = {
            "Authorization": f"Bearer {API_KEY}",
        }

        response = requests.get(url, params=params, headers=headers)

        return response.json()
