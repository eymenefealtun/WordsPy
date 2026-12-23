import requests

TIMEOUT_SECONDS = 30


def get_main_url(language):
    return f"https://raw.githubusercontent.com/eymenefealtun/all-words-in-all-languages/main/{language}/{language}.txt"


def extract_array(language_name):
    response = requests.get(get_main_url(language_name), timeout=TIMEOUT_SECONDS)
    response.raise_for_status()
    response.encoding = "utf-8"  # GitHub names no charset for some lists, and requests would guess
    return response.text.split(",")

