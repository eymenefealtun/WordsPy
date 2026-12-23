import requests

from .Cache import read_list, save_list

TIMEOUT_SECONDS = 30
CHECK_TIMEOUT_SECONDS = 3  # for connecting when a saved list is at hand, which can be used instead


def get_main_url(language):
    return f"https://raw.githubusercontent.com/eymenefealtun/all-words-in-all-languages/main/{language}/{language}.txt"


def download_text(language_name):
    """Returns the list as one text. One that is saved is downloaded only if it has changed on GitHub."""
    etag, content = read_list(language_name)
    try:
        with requests.get(
            get_main_url(language_name),
            headers={"If-None-Match": etag} if etag else {},
            timeout=TIMEOUT_SECONDS if content is None else (CHECK_TIMEOUT_SECONDS, TIMEOUT_SECONDS),
            stream=True,
        ) as response:
            response.raise_for_status()
            if response.status_code != 304:  # 304 means that the saved list is still the current one
                # Old versions of urllib3 would return half of the list if the connection breaks.
                response.raw.enforce_content_length = True
                content = response.content
                save_list(language_name, response.headers.get("ETag", ""), content)
    except requests.RequestException:
        if content is None:
            raise
    return content.decode(errors="replace")


def extract_array(language_name):
    return download_text(language_name).split(",")

