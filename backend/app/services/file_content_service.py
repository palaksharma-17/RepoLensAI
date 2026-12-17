
import os
import requests
import base64
from dotenv import load_dotenv

load_dotenv()

GITHUB_API_URL = "https://api.github.com"

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}


def get_file_content(owner: str, repo: str, file_path: str):

    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/contents/{file_path}"

    response = requests.get(
        url,
        headers=HEADERS
    )

    response.raise_for_status()

    file_data = response.json()

    content = base64.b64decode(file_data["content"]).decode("utf-8")

    return content
