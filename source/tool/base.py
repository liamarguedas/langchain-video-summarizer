from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()


@tool
def get_video_transcription(url: str):
    """
    Tool that recieves a youtube URL
    and returns the transcription of the video
    Args:
        url: str,  the url of the video passed by the user.
    Returns:
        String video_transcription
    """
    return None
