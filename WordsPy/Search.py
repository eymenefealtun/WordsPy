"""Finds words by their letters, which are compared and counted the way the readers of each language do it."""

import re
from functools import lru_cache
from itertools import count
from operator import index
from unicodedata import category, combining, normalize
from zlib import crc32

from .Letters import ALSO_FINDS, OWN_LETTERS, SAME_LETTERS, STROKES

CHUNK_SIZE = 1_000_000
BOXES = 4096


def is_accent(mark):
    """Tells accents, points and nuktas from the vowel signs and tone marks that writers never leave out."""
    order = combining(mark)
    return mark != "\u1037" and (order in (1, 7) or 10 <= order <= 36 or order >= 200)


MARKS = [c for c in map(chr, range(0x300, 0x3100)) if category(c).startswith("M")]
ACCENTS = "".join(filter(is_accent, MARKS))

# Invisible joiners, and the vowel points and the stretching line of Arabic script. Writers add and drop them freely.
IGNORED = "\u200c\u200d\u0640\u064b-\u0652\u0670"

# A letter goes on with signs, and in Indic scripts with consonants that melt into the one before them:
# "हिन्दी" is six codes but two letters. Three Myanmar vowel signs stand on their own.
SIGNS = "".join(c for c in MARKS if c not in "\u102b\u102c\u1038") + "\u0e33\u0eb3" + IGNORED
VIRAMAS = "\u094d\u09cd\u0a4d\u0acd\u0b4d\u0c4d\u0ccd\u0d4d\u0d4e\u1039\u17d2"
VOWELS = "".join(chr(block + x) for block in range(0x900, 0xD80, 0x80) for x in [*range(4, 21), 0x50, 0x60, 0x61])
CONSONANT = rf"(?![{VOWELS}\u0972-\u0977\u0d7a-\u0d7f])\w"
JOINED = (
    rf"(?<=[{VIRAMAS}\u0bcd\u200d])(?:"  # only for speed: it rules out most consonants at once
    rf"(?:(?<=[{VIRAMAS}])|(?<=[{VIRAMAS}]\u200d)|(?<=\u0dca\u200d)){CONSONANT}"
    "|(?<=\u0b95\u0bcd)\u0bb7|(?<=\u0bb8\u0bcd)\u0bb0(?=\u0bc0))"  # Tamil has only two: க்ஷ and ஸ்ரீ
)
INSIDE = f"(?:[{SIGNS}]|{JOINED})"

WORD_START = f",[{IGNORED}]*(?![{IGNORED}])"
WORD_END = "(?![^,])"

# Full-width letters and half-width katakana. Not the full-width comma, which would split a word.
OTHER_WIDTH = re.compile("[！-＋－-～｡-ﾟ]+")


def take_apart(letter):
    base, *marks = normalize("NFD", letter).translate(STROKES)
    return base, marks


# Letters with an accent, by the letter under it.
ACCENTED = {}
for letter in map(chr, range(0xC0, 0x2000)):
    base, marks = take_apart(letter)
    if marks and all(map(is_accent, marks)) and letter == letter.lower():
        ACCENTED.setdefault(base, []).append(letter)


@lru_cache(maxsize=10_000)
def without_accent(letter, own_letters):
    base, marks = take_apart(letter)
    if not all(map(is_accent, marks)):
        return letter
    for own in own_letters:
        own_base, own_marks = take_apart(own)
        if own_base == base and set(own_marks) <= set(marks):
            return own
    return base


def fold(text, language):
    """Writes the text the way the search compares it: in lower case, with one code for each letter."""
    if language in ("Azerbaijani", "Turkish"):
        text = normalize("NFC", text).replace("İ", "i").replace("I", "ı")
    text = normalize("NFC", text.lower()).replace("\u0307", "")  # Python writes a lower case İ as i and a dot
    if language in ("Chinese", "Japanese"):
        text = OTHER_WIDTH.sub(lambda match: normalize("NFKC", match[0]), text)
    for old, new in {**SAME_LETTERS[""], **SAME_LETTERS.get(language, {})}.items():
        text = text.replace(old, new)
    return text


def chunks(text):
    """Cuts the text at commas into parts that do not take much memory to work on."""
    start = end = 0
    while end != -1:
        end = text.find(",", start + CHUNK_SIZE)
        yield text[start:] if end == -1 else text[start:end]
        start = end + 1


class Query:
    """Turns what is typed into regular expressions for folded words."""

    def __init__(self, language, accents):
        self.language = language
        self.accents = accents  # "exact", "typed" when only the typed ones have to be there, or "ignored"
        self.has_accents = False
        self.own = tuple(fold(f"{OWN_LETTERS['']} {OWN_LETTERS.get(language, '')}", language).split())
        self.also = {}
        if accents != "exact":
            self.also = {x: y for x, y in ALSO_FINDS[""].items() if x not in self.own and y not in self.own}
            self.also.update(ALSO_FINDS.get(language, {}))
        longest_first = sorted(self.also, key=len, reverse=True)
        self.tokens = re.compile("|".join([*longest_first, f".[{ACCENTS}]*"]), re.DOTALL)

    def letter(self, typed):
        plain = without_accent(typed, self.own)
        self.has_accents |= typed != plain
        if self.accents == "exact" or (self.accents == "typed" and typed != plain):
            return f"{re.escape(typed)}[{IGNORED}]*(?![{ACCENTS}])"
        if len(plain) == 1:
            accented = [x for x in ACCENTED.get(take_apart(plain)[0], []) if without_accent(x, self.own) == plain]
            other_letters = [f"(?!{x[1:]})" for x in self.own if x[0] == plain and x[1:]]
            plain = f"[{re.escape(plain)}{''.join(accented)}]{''.join(other_letters)}"
        return f"{plain}[{ACCENTS}{IGNORED}]*"

    def letters(self, typed):
        return "".join(map(self.letter, re.findall(f".[{ACCENTS}]*", typed, re.DOTALL)))

    def expression(self, typed):
        typed = re.sub(f"[{IGNORED}]", "", fold(typed, self.language))
        result = ""
        for part in self.tokens.findall(typed):
            if part in self.also:
                found, bracket, condition = self.also[part].partition("(")
                result += f"(?:{self.letters(part)}|{self.letters(found)}{bracket}{condition})"
            else:
                result += self.letter(part)
        return result


class WordIndex:
    """Tells at once whether a list has a word.

    A set of the words would take several times as much memory as the list. Here they are put into boxes, each a text
    of its own, and the letters of a word without their accents say which box it is in.
    """

    def __init__(self, text, language):
        self.language = language
        self.query = Query(language, "ignored")
        accented = (x for letters in ACCENTED.values() for x in letters if without_accent(x, self.query.own) != x)
        self.accented = re.compile(f".[{ACCENTS}]+|[{''.join(accented)}]", re.DOTALL)

        boxes = [[] for _ in range(BOXES)]
        for chunk in chunks(text):
            words = re.sub(f"[{IGNORED}]", "", fold(chunk, language))
            new = [[] for _ in range(BOXES)]
            for word, number in zip(words.split(","), self.numbers(self.plain(words))):
                new[number].append(word)
            for box, new_words in zip(boxes, new):
                box.append(",".join(new_words))
        self.boxes = [f",{','.join(box)}," for box in boxes]

    def plain(self, words):
        """Writes words that fit each other in the same way, once accents are ignored."""
        for letter in sorted(set(self.accented.findall(words)), key=len, reverse=True):
            words = words.replace(letter, without_accent(letter, self.query.own))
        for typed, found in self.query.also.items():
            words = words.replace(found.partition("(")[0], typed)
        return words

    @staticmethod
    def numbers(words):
        """Gives the number of the box for each word. It has to be the same in every process, which hash() is not."""
        return (crc32(word) % BOXES for word in words.encode(errors="replace").split(b","))

    def has(self, word, ignore_accents):
        word = re.sub(f"[{IGNORED}]", "", fold(word, self.language))
        if not word or "," in word:
            return False
        plain = self.plain(word)
        box = self.boxes[next(self.numbers(plain))]
        if f",{word}," in box:
            return True
        if not ignore_accents or f",{plain}," not in self.plain(box):
            return False
        return bool(re.search(f",{self.query.expression(word)}{WORD_END}", box))


def find(text, language, simple, full):
    """Gives the words that fit. The simple expression is faster, and does for text without any signs."""
    has_signs = re.compile(f"[{SIGNS}]").search
    found = []
    for chunk in chunks(text):
        folded = "," + fold(chunk, language)
        expression = full if full != simple and has_signs(folded) else simple
        numbers = []
        number = position = 0
        for match in expression.finditer(folded):
            number += folded.count(",", position, match.start())
            position = match.start()
            numbers.append(number)
        if numbers:
            words = chunk.split(",")
            found += [words[number] for number in numbers]
    return found


def search_words(text, language, starts_with, ends_with, contains, pattern, length, min_length, max_length, ignore_accents):
    lowest = max([1] + [index(x) for x in (length, min_length) if x is not None])
    highest = min([index(x) for x in (length, max_length) if x is not None], default=None)
    typed = [starts_with or "", ends_with or "", contains or "", pattern or ""]
    if "," in "".join(typed) or (highest is not None and highest < lowest):
        return []

    def conditions(query, signs):
        groups = count(1)

        def any_letter():
            # The group takes all signs of the letter, and nothing makes it give some back.
            return f"(?:[^,](?=({INSIDE}*))\\{next(groups)})" if signs else "[^,]"

        if starts_with:
            yield query.expression(starts_with)
        if lowest > 1 or highest is not None:
            yield f"{any_letter()}{{{lowest},{'' if highest is None else highest}}}{WORD_END}"
        if pattern:
            result = ""
            for number, part in enumerate(pattern.split(".")):
                if number:
                    # ".ी" stands for a letter with this vowel sign, and only here the dot may leave a sign over.
                    result += f"[^,]{INSIDE}*" if re.match(f"[{SIGNS}]", part) else any_letter()
                if part:
                    result += query.expression(part) + (f"(?!{INSIDE})" if signs else "")
            yield result + WORD_END
        if ends_with:
            yield f"[^,]*{query.expression(ends_with)}{WORD_END}"
        if contains:
            yield f"[^,]*?{query.expression(contains)}"

    # A typed accent has to be there. Only when no word fits it is ignored too: the Spanish list has no accents at all.
    for accents in ["typed", "ignored"] if ignore_accents else ["exact"]:
        query = Query(language, accents)
        simple, full = (
            re.compile(WORD_START + "".join(f"(?={x})" for x in conditions(query, signs))) for signs in (False, True)
        )
        found = find(text, language, simple, full)
        if found or not query.has_accents:
            break
    return found
