from .Helpers import download_text, extract_array
from .Search import WordIndex, search_words


class WordList:
    """What every language can do."""

    folder = None  # its name in the data repository, where it is not the name of the class
    _text = None
    _index = None

    def _get_folder(self):
        return self.folder or type(self).__name__

    def _get_text(self):
        if self._text is None:
            self._text = download_text(self._get_folder())
        return self._text

    def get_all_words(self):
        return extract_array(self._get_folder()) if self._text is None else self._text.split(",")

    def search(
        self,
        *,
        starts_with=None,
        ends_with=None,
        contains=None,
        pattern=None,
        length=None,
        min_length=None,
        max_length=None,
        ignore_accents=True,
    ):
        """Returns the words that fit everything that is given.

        pattern is the whole word with a dot for every letter that may be anything: "k.t.p" finds "kitap" and "kutup".
        length counts letters as they are read, so a vowel sign belongs to its letter: "हिन्दी" has two.

        Capitals make no difference. "a" also finds "â", but "o" does not find "ö" where that is a letter of its own,
        as in Turkish. An accent that is typed has to be there, unless no word fits. With ignore_accents=False
        accents always have to be the same.

        The first search downloads the list and keeps it for the next ones.
        """
        return search_words(
            self._get_text(),
            type(self).__name__,
            starts_with,
            ends_with,
            contains,
            pattern,
            length,
            min_length,
            max_length,
            ignore_accents,
        )

    def has_word(self, word, *, ignore_accents=True):
        """Tells whether the list has the word.

        Letters are compared as in search(): capitals and accents make no difference. With ignore_accents=False
        accents have to be the same.

        The first call prepares the list, which takes a few seconds for the longest ones. After that it is immediate.
        """
        if self._index is None:
            self._index = WordIndex(self._get_text(), type(self).__name__)
        return self._index.has(word, ignore_accents)


class Afrikaans(WordList):
    pass


class Amharic(WordList):
    pass


class Arabic(WordList):
    pass


class Armenian(WordList):
    pass


class Azerbaijani(WordList):
    pass


class Basque(WordList):
    pass


class Belarusian(WordList):
    pass


class Bengali(WordList):
    pass


class Bosnian(WordList):
    pass


class Bulgarian(WordList):
    pass


class Catalan(WordList):
    pass


class Cebuano(WordList):
    pass


class Chichewa(WordList):
    pass


class Chinese(WordList):
    pass


class Corsican(WordList):
    pass


class Croatian(WordList):
    pass


class Czech(WordList):
    pass


class Danish(WordList):
    pass


class Dutch(WordList):
    pass


class English(WordList):
    pass


class Esperanto(WordList):
    pass


class Estonian(WordList):
    pass


class Filipino(WordList):
    pass


class Finnish(WordList):
    pass


class French(WordList):
    pass


class Frisian(WordList):
    pass


class Galician(WordList):
    pass


class Georgian(WordList):
    pass


class German(WordList):
    pass


class Greek(WordList):
    pass


class Gujarati(WordList):
    pass


class HaitianCreole(WordList):
    folder = "Haitian%20Creole"


class Hausa(WordList):
    pass


class Hawaiian(WordList):
    pass


class Hebrew(WordList):
    pass


class Hindi(WordList):
    pass


class Hmong(WordList):
    pass


class Hungarian(WordList):
    pass


class Icelandic(WordList):
    pass


class Igbo(WordList):
    pass


class Indonesian(WordList):
    pass


class Irish(WordList):
    pass


class Italian(WordList):
    pass


class Japanese(WordList):
    pass


class Javanese(WordList):
    pass


class Kabyle(WordList):
    pass


class Kannada(WordList):
    pass


class Kazakh(WordList):
    pass


class Khmer(WordList):
    pass


class Kinyarwanda(WordList):
    pass


class Korean(WordList):
    pass


class Kurdish(WordList):
    pass


class Kyrgyz(WordList):
    pass


class Lao(WordList):
    pass


class Latin(WordList):
    pass


class Latvian(WordList):
    pass


class Lithuanian(WordList):
    pass


class Luxembourgish(WordList):
    pass


class Macedonian(WordList):
    pass


class Malagasy(WordList):
    pass


class Malay(WordList):
    pass


class Malayalam(WordList):
    pass


class Maltese(WordList):
    pass


class Maori(WordList):
    pass


class Marathi(WordList):
    pass


class Mongolian(WordList):
    pass


class Myanmar(WordList):
    pass


class Nepali(WordList):
    pass


class Norwegian(WordList):
    pass


class Occitan(WordList):
    pass


class Odia(WordList):
    pass


class Pashto(WordList):
    pass


class Persian(WordList):
    pass


class Polish(WordList):
    pass


class Portuguese(WordList):
    pass


class Punjabi(WordList):
    pass


class Romanian(WordList):
    pass


class Russian(WordList):
    pass


class Samoan(WordList):
    pass


class Sanskrit(WordList):
    pass


class ScotsGaelic(WordList):
    folder = "Scots%20Gaelic"


class Serbian(WordList):
    pass


class Sesotho(WordList):
    pass


class Shona(WordList):
    pass


class Sindhi(WordList):
    pass


class Sinhala(WordList):
    pass


class Slovak(WordList):
    pass


class Slovenian(WordList):
    pass


class Somali(WordList):
    pass


class Spanish(WordList):
    pass


class Sundanese(WordList):
    pass


class Swahili(WordList):
    pass


class Swedish(WordList):
    pass


class Tajik(WordList):
    pass


class Tamil(WordList):
    pass


class Tatar(WordList):
    pass


class Telugu(WordList):
    pass


class Thai(WordList):
    pass


class Turkish(WordList):
    pass


class Turkmen(WordList):
    pass


class Ukrainian(WordList):
    pass


class Ukranian(WordList):  # the old, misspelled name, for code that still has it
    folder = "Ukrainian"


class Urdu(WordList):
    pass


class Uyghur(WordList):
    pass


class Uzbek(WordList):
    pass


class Vietnamese(WordList):
    pass


class Welsh(WordList):
    pass


class Xhosa(WordList):
    pass


class Yiddish(WordList):
    pass


class Yoruba(WordList):
    pass


class Zulu(WordList):
    pass
