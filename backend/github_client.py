import requests
import base64
import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}


def get_github_user(username):
    url = f"https://api.github.com/users/{username}"

    response = requests.get(
        url,
        headers=HEADERS
    )

    print("GitHub User API Status:", response.status_code)

    if response.status_code == 200:
        return response.json()

    print("GitHub API Error:", response.text)
    return None


def get_repositories(username):
    url = f"https://api.github.com/users/{username}/repos"

    params = {
        "per_page": 100,
        "sort": "updated"
    }

    response = requests.get(
        url,
        headers=HEADERS,
        params=params
    )

    print("GitHub Repository API Status:", response.status_code)

    if response.status_code == 200:
        return response.json()

    print("GitHub API Error:", response.text)
    return None


def get_repository(username, repository_name):
    url = f"https://api.github.com/repos/{username}/{repository_name}"

    response = requests.get(
        url,
        headers=HEADERS
    )

    if response.status_code == 200:
        return response.json()

    print("GitHub API Error:", response.text)
    return None


def get_repository_readme(username, repository_name):
    url = f"https://api.github.com/repos/{username}/{repository_name}/readme"

    response = requests.get(
        url,
        headers=HEADERS
    )

    if response.status_code == 200:
        try:
            data = response.json()

            encoded_content = data["content"]

            decoded_content = base64.b64decode(
                encoded_content
            ).decode("utf-8")

            return decoded_content

        except Exception as error:
            print("README decoding error:", error)

    return None


def get_repository_languages(username, repository_name):
    url = f"https://api.github.com/repos/{username}/{repository_name}/languages"

    response = requests.get(
        url,
        headers=HEADERS
    )

    if response.status_code == 200:
        return response.json()

    print("GitHub Languages API Error:", response.text)
    return None