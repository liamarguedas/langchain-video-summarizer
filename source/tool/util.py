import re


def extract_video_id(url: str):
    match = re.search(r"v=([A-Za-z0-9_-]+)", url)
    if match:
        video_id = match.group(1)
        return video_id
    return None
