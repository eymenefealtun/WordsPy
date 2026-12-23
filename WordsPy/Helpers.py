import requests

TIMEOUT_SECONDS = 30


def get_main_url(language):
    return f"https://raw.githubusercontent.com/eymenefealtun/all-words-in-all-languages/main/{language}/{language}.txt"


def download_text(language_name):
    with requests.get(get_main_url(language_name), timeout=TIMEOUT_SECONDS, stream=True) as response:
        response.raise_for_status()
        # Old versions of urllib3 would return half of the list if the connection breaks.
        response.raw.enforce_content_length = True
        response.encoding = "utf-8"  # GitHub names no charset for some lists, and requests would guess
        return response.text


def extract_array(language_name):
    return download_text(language_name).split(",")

