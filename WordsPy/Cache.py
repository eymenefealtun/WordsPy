import os
import warnings
import zlib
from contextlib import suppress
from uuid import uuid4

cache_folder = None  # no list is saved until use_cache() is called


def use_cache(folder=None):
    """Saves every list that is downloaded from now on, so that the next start of the program does not download it.

    Without a folder the lists are saved in ~/.cache/wordspy. Call this once, at the start of the program.

    A saved list is downloaded again when it has changed on GitHub. When GitHub cannot be reached, it is used as it is.
    """
    global cache_folder
    if folder is None:
        folder = os.path.join(os.environ.get("XDG_CACHE_HOME") or "~/.cache", "wordspy")
    cache_folder = os.path.abspath(os.path.expanduser(folder))


def get_path(language):
    return os.path.join(cache_folder, f"{language}.wordspy")


def read_list(language):
    """Returns the ETag and the content of a saved list, or None for both where there is none or it is damaged.

    The ETag is a mark that GitHub gives to a file. It changes with the content.
    """
    if cache_folder is not None:
        with suppress(OSError, zlib.error), open(get_path(language), "rb") as file:
            etag, _, content = zlib.decompress(file.read()).partition(b"\n")
            return etag.decode(), content
    return None, None


def save_list(language, etag, content):
    if cache_folder is None:
        return
    packed = zlib.compress(etag.encode() + b"\n" + content, 1)
    path = get_path(language)
    unfinished = f"{path}.{uuid4().hex}"
    try:
        os.makedirs(cache_folder, exist_ok=True)
        with open(unfinished, "wb") as file:
            file.write(packed)
        os.replace(unfinished, path)  # in one step, so that no other program ever reads half of a list
    except OSError as error:
        warnings.warn(f"WordsPy could not save the list in {cache_folder}: {error.strerror}")
    finally:
        with suppress(OSError):  # it is still there if something went wrong
            os.remove(unfinished)
