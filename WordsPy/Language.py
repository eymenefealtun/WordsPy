import re

from .Helpers import download_text, extract_array
from .Search import WordIndex, search_words


class WordList:
    """What every language can do."""

    folder = None  # its name in the data repository, where it is not the name of the class
    codes = ()  # of ISO 639, the usual one first, then the others that mean the same language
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

        The first call prepares the list, which takes up to 15 seconds for the longest ones. After that it is immediate.
        """
        if self._index is None:
            self._index = WordIndex(self._get_text(), type(self).__name__)
        return self._index.has(word, ignore_accents)


class Afrikaans(WordList):
    codes = ("af", "afr")


class Amharic(WordList):
    codes = ("am", "amh")


class Arabic(WordList):
    codes = ("ar", "ara", "arb")


class Armenian(WordList):
    codes = ("hy", "hye", "arm")


class Azerbaijani(WordList):
    codes = ("az", "aze", "azj")


class Basque(WordList):
    codes = ("eu", "eus", "baq")


class Belarusian(WordList):
    codes = ("be", "bel")


class Bengali(WordList):
    codes = ("bn", "ben")


class Bosnian(WordList):
    codes = ("bs", "bos")


class Bulgarian(WordList):
    codes = ("bg", "bul")


class Catalan(WordList):
    codes = ("ca", "cat")


class Cebuano(WordList):
    codes = ("ceb",)


class Chichewa(WordList):
    codes = ("ny", "nya")


class Chinese(WordList):
    codes = ("zh", "zho", "chi", "cmn")


class Corsican(WordList):
    codes = ("co", "cos")


class Croatian(WordList):
    codes = ("hr", "hrv")


class Czech(WordList):
    codes = ("cs", "ces", "cze")


class Danish(WordList):
    codes = ("da", "dan")


class Dutch(WordList):
    codes = ("nl", "nld", "dut")


class English(WordList):
    codes = ("en", "eng")


class Esperanto(WordList):
    codes = ("eo", "epo")


class Estonian(WordList):
    codes = ("et", "est", "ekk")


class Filipino(WordList):
    codes = ("fil", "tl", "tgl")


class Finnish(WordList):
    codes = ("fi", "fin")


class French(WordList):
    codes = ("fr", "fra", "fre")


class Frisian(WordList):
    codes = ("fy", "fry")


class Galician(WordList):
    codes = ("gl", "glg")


class Georgian(WordList):
    codes = ("ka", "kat", "geo")


class German(WordList):
    codes = ("de", "deu", "ger")


class Greek(WordList):
    codes = ("el", "ell", "gre")


class Gujarati(WordList):
    codes = ("gu", "guj")


class HaitianCreole(WordList):
    folder = "Haitian Creole"
    codes = ("ht", "hat")


class Hausa(WordList):
    codes = ("ha", "hau")


class Hawaiian(WordList):
    codes = ("haw",)


class Hebrew(WordList):
    codes = ("he", "heb", "iw")


class Hindi(WordList):
    codes = ("hi", "hin")


class Hmong(WordList):
    codes = ("hmn", "mww")


class Hungarian(WordList):
    codes = ("hu", "hun")


class Icelandic(WordList):
    codes = ("is", "isl", "ice")


class Igbo(WordList):
    codes = ("ig", "ibo")


class Indonesian(WordList):
    codes = ("id", "ind", "in")


class Irish(WordList):
    codes = ("ga", "gle")


class Italian(WordList):
    codes = ("it", "ita")


class Japanese(WordList):
    codes = ("ja", "jpn")


class Javanese(WordList):
    codes = ("jv", "jav", "jw")


class Kabyle(WordList):
    codes = ("kab",)


class Kannada(WordList):
    codes = ("kn", "kan")


class Kazakh(WordList):
    codes = ("kk", "kaz")


class Khmer(WordList):
    codes = ("km", "khm")


class Kinyarwanda(WordList):
    codes = ("rw", "kin")


class Korean(WordList):
    codes = ("ko", "kor")


class Kurdish(WordList):
    codes = ("ku", "kur", "kmr")


class Kyrgyz(WordList):
    codes = ("ky", "kir")


class Lao(WordList):
    codes = ("lo", "lao")


class Latin(WordList):
    codes = ("la", "lat")


class Latvian(WordList):
    codes = ("lv", "lav", "lvs")


class Lithuanian(WordList):
    codes = ("lt", "lit")


class Luxembourgish(WordList):
    codes = ("lb", "ltz")


class Macedonian(WordList):
    codes = ("mk", "mkd", "mac")


class Malagasy(WordList):
    codes = ("mg", "mlg", "plt")


class Malay(WordList):
    codes = ("ms", "msa", "may", "zsm")


class Malayalam(WordList):
    codes = ("ml", "mal")


class Maltese(WordList):
    codes = ("mt", "mlt")


class Maori(WordList):
    codes = ("mi", "mri", "mao")


class Marathi(WordList):
    codes = ("mr", "mar")


class Mongolian(WordList):
    codes = ("mn", "mon", "khk")


class Myanmar(WordList):
    codes = ("my", "mya", "bur")


class Nepali(WordList):
    codes = ("ne", "nep", "npi")


class Norwegian(WordList):
    codes = ("no", "nor", "nb", "nob", "nn", "nno")


class Occitan(WordList):
    codes = ("oc", "oci")


class Odia(WordList):
    codes = ("or", "ori", "ory")


class Pashto(WordList):
    codes = ("ps", "pus", "pbt", "pbu")


class Persian(WordList):
    codes = ("fa", "fas", "per", "pes")


class Polish(WordList):
    codes = ("pl", "pol")


class Portuguese(WordList):
    codes = ("pt", "por")


class Punjabi(WordList):
    codes = ("pa", "pan")


class Romanian(WordList):
    codes = ("ro", "ron", "rum", "mo")


class Russian(WordList):
    codes = ("ru", "rus")


class Samoan(WordList):
    codes = ("sm", "smo")


class Sanskrit(WordList):
    codes = ("sa", "san")


class ScotsGaelic(WordList):
    folder = "Scots Gaelic"
    codes = ("gd", "gla")


class Serbian(WordList):
    codes = ("sr", "srp")


class Sesotho(WordList):
    codes = ("st", "sot")


class Shona(WordList):
    codes = ("sn", "sna")


class Sindhi(WordList):
    codes = ("sd", "snd")


class Sinhala(WordList):
    codes = ("si", "sin")


class Slovak(WordList):
    codes = ("sk", "slk", "slo")


class Slovenian(WordList):
    codes = ("sl", "slv")


class Somali(WordList):
    codes = ("so", "som")


class Spanish(WordList):
    codes = ("es", "spa")


class Sundanese(WordList):
    codes = ("su", "sun")


class Swahili(WordList):
    codes = ("sw", "swa", "swh")


class Swedish(WordList):
    codes = ("sv", "swe")


class Tajik(WordList):
    codes = ("tg", "tgk")


class Tamil(WordList):
    codes = ("ta", "tam")


class Tatar(WordList):
    codes = ("tt", "tat")


class Telugu(WordList):
    codes = ("te", "tel")


class Thai(WordList):
    codes = ("th", "tha")


class Turkish(WordList):
    codes = ("tr", "tur")


class Turkmen(WordList):
    codes = ("tk", "tuk")


class Ukrainian(WordList):
    codes = ("uk", "ukr")


class Ukranian(WordList):  # the old, misspelled name, for code that still has it
    folder = "Ukrainian"


class Urdu(WordList):
    codes = ("ur", "urd")


class Uyghur(WordList):
    codes = ("ug", "uig")


class Uzbek(WordList):
    codes = ("uz", "uzb", "uzn")


class Vietnamese(WordList):
    codes = ("vi", "vie")


class Welsh(WordList):
    codes = ("cy", "cym", "wel")


class Xhosa(WordList):
    codes = ("xh", "xho")


class Yiddish(WordList):
    codes = ("yi", "yid", "ji", "ydd")


class Yoruba(WordList):
    codes = ("yo", "yor")


class Zulu(WordList):
    codes = ("zu", "zul")


# Every language by its name and its codes.
LANGUAGES = {
    name.lower(): language for language in WordList.__subclasses__() for name in (language.__name__, *language.codes)
}


def get_language(code):
    """Returns the language with this ISO 639 code: "tr" and "tur" give Turkish(). Its English name works as well.

    A country or a script after the code makes no difference, as in "tr-TR".
    """
    known = re.sub(r"\s|[-_.@].*", "", code.lower())
    if known not in LANGUAGES:
        raise ValueError(f"no word list for the language {code!r}, see get_all_languages()")
    return LANGUAGES[known]()


def get_all_languages():
    """Returns the names of all languages by their codes: {"af": "Afrikaans", "am": "Amharic", ...}."""
    return {
        language.codes[0]: language.folder or language.__name__ for language in LANGUAGES.values() if language.codes
    }
