import requests


BASE_URL = "https://api.github.com/users"

session = requests.Session()


def _request(url):
    """
    Send GET request to GitHub API.
    """

    try:

        response = session.get(
            url,
            timeout=10
        )

    except requests.RequestException:

        raise Exception("Network Error. Please check your internet connection.")

    if response.status_code == 404:
        raise Exception("GitHub user not found.")

    if response.status_code == 403:
        raise Exception("GitHub API rate limit exceeded. Try again later.")

    if response.status_code != 200:
        raise Exception(
            f"GitHub API Error ({response.status_code})"
        )

    return response.json()


def get_user(username):
    """
    Return GitHub user information.
    """

    return _request(
        f"{BASE_URL}/{username}"
    )


def get_repositories(username):
    """
    Return GitHub repositories.
    """

    return _request(
        f"{BASE_URL}/{username}/repos"
    )