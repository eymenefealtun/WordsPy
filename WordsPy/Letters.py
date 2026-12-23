"""What a search has to know about the letters of each language. The keys are the class names in Language.py."""

from unicodedata import normalize

# Letters with a mark that the language counts as letters of their own: "o" does not find "ö" in Turkish.
# Any other mark is an accent, which a search may leave out: "a" also finds "â".
OWN_LETTERS = {
    "": "й ї ў ѓ ќ ӣ ӯ ड़ ढ़ ড় ঢ় য় ଡ଼ ଢ଼ ਖ਼ ਗ਼ ਜ਼ ਫ਼ ਲ਼ ਸ਼",  # in every language that has them
    "Azerbaijani": "ç ğ ı ö ş ü",
    "Basque": "ñ",
    "Belarusian": "ё",
    "Bosnian": "č ć đ š ž",
    "Croatian": "č ć đ š ž",
    "Czech": "č ř š ž",
    "Danish": "å ä æ ö ø",
    "Esperanto": "ĉ ĝ ĥ ĵ ŝ ŭ",
    "Estonian": "ä õ ö š ü ž",
    "Filipino": "ñ",
    "Finnish": "å ä ö",
    "Galician": "ñ",
    "German": "ä ö ü",
    "Hungarian": "ö ő ü ű",
    "Icelandic": "á æ ð é í ó ö ú ý",
    "Igbo": "ị ṅ ọ ụ",
    "Kabyle": "č ḍ ǧ ḥ ṛ ṣ ṭ ẓ",
    "Kazakh": "ё",
    "Kurdish": "ç ê î ş û",
    "Kyrgyz": "ё",
    "Latvian": "č ģ ķ ļ ņ ŗ š ž",
    "Lithuanian": "č š ž",
    "Maltese": "ċ ġ ħ ż",
    "Mongolian": "ё",
    "Norwegian": "å ä æ ö ø",
    "Pashto": "\u0622 \u0626",  # alef with madda, yeh with hamza
    "Persian": "\u0622 \u0626",
    "Polish": "ą ć ę ł ń ó ś ź ż",
    "Romanian": "ă â î ș ț",
    "Sindhi": "\u0622 \u0626",
    "Slovak": "ä č ô š ž",
    "Slovenian": "č ć đ š ž",
    "Spanish": "ñ",
    "Swedish": "å ä ö ø",
    "Tajik": "ё",
    "Tatar": "ё",
    "Turkish": "ç ğ ı ö ş ü",
    "Turkmen": "ä ç ň ö ş ü ý ž",
    "Urdu": "\u0622 \u0626",
    "Uyghur": "\u0626",
    "Vietnamese": "ă â đ ê ô ơ ư",
    "Yoruba": "ẹ ọ ṣ",
}

# Unicode has no plain letter and mark for these, so they are given a mark here.
STROKES = str.maketrans({"ø": "o\u0338", "ł": "l\u0338", "đ": "d\u0338", "ħ": "h\u0338", "ı": "i\u0338"})

# The same letter under another code, from another keyboard, an older text or, in the Estonian list, by mistake.
SAME_LETTERS = {
    "": {
        "ς": "σ",
        "ð": "đ",  # their capitals look the same: Ð Đ
        "\u0945\u0902": "\u0901",  # Devanagari candra e with a dot looks the same as candrabindu
        **{x: normalize("NFKC", x) for x in "µſﬀﬁﬂﬃﬄﬅﬆĳŀŉǆǉǌᵈᵉʳˢ"},
        **dict.fromkeys("\u2019\u2018\u02bc\u02bb\u02b9\u02be\u2032\u05f3`´", "'"),
        **dict.fromkeys("\u2010\u2011\u2012\u2013\u2014\u05be", "-"),
    },
    "Arabic": {"\u06a9": "\u0643", "\u06cc": "\u064a"},  # Persian kaf and yeh
    "Azerbaijani": {"ә": "ə", "ǝ": "ə"},
    "Bengali": {"ত্\u200d": "ৎ"},
    "Dutch": {"ij": "ĳ"},
    "Estonian": {"ð": "š", "þ": "ž"},
    "Hausa": {"ƴ": "'y"},
    "Kabyle": {"ε": "ɛ", "γ": "ɣ"},
    "Khmer": {
        "\u17d2\u178a": "\u17d2\u178f",  # da and ta look alike under a letter
        **{f"\u17d2\u179a\u17d2{chr(x)}": f"\u17d2{chr(x)}\u17d2\u179a" for x in range(0x1780, 0x17A3)},  # ro comes last
    },
    "Lao": {
        "ຫນ": "ໜ",
        "ຫມ": "ໝ",
        **{"\u0ecd" + tone + "\u0eb2": tone + "\u0eb3" for tone in ["", "\u0ec8", "\u0ec9", "\u0eca", "\u0ecb"]},
    },
    "Malayalam": {"ണ്\u200d": "ൺ", "ന്\u200d": "ൻ", "ര്\u200d": "ർ", "ല്\u200d": "ൽ", "ള്\u200d": "ൾ", "\u0d4c": "\u0d57"},
    "Marathi": {"र्\u200d": "ऱ्", "अ\u0945": "\u0972"},
    "Myanmar": {"\u1025\u103a": "\u1009\u103a", "\u1025\u1037\u103a": "\u1009\u1037\u103a", "\u101e\u103c": "\u1029", "\u1040": "\u101d"},
    "Odia": {"\u0b35": "\u0b71", "\u0b4d\u0b2f": "\u0b4d\u0b5f"},  # wa, and ya under a letter
    "Pashto": {"\u0643": "\u06a9", "\u0649": "\u06cc", "\u06af": "\u06ab"},  # kaf, yeh, gaf
    "Persian": {"\u0643": "\u06a9", "\u064a": "\u06cc", "\u0649": "\u06cc"},  # Arabic kaf and yeh
    "Romanian": {"ş": "ș", "ţ": "ț"},
    "Sindhi": {"\u0643": "\u06aa", "\u06cc": "\u064a", "\u0649": "\u064a", "\u06be": "\u0647", "\u06c1": "\u0647"},  # kaf, yeh, heh
    "Tamil": {"ஶ்ரீ": "ஸ்ரீ"},
    "Thai": {
        "เเ": "แ",
        "\u0e45": "\u0e32",
        **{"\u0e4d" + tone + "\u0e32": tone + "\u0e33" for tone in ["", "\u0e48", "\u0e49", "\u0e4a", "\u0e4b"]},
    },
    "Urdu": {
        **{"\u0643": "\u06a9", "\u064a": "\u06cc", "\u0649": "\u06cc"},  # kaf, yeh
        **{"\u0647": "\u06c1", "\u0629": "\u06c3", "\u06c0": "\u06c2", "\u06d3": "\u0626\u06d2"},  # heh, yeh with hamza
    },
    "Uyghur": {"\u06a9": "\u0643"},
    "Yiddish": {"\u05f0": "\u05d5\u05d5", "\u05f1": "\u05d5\u05d9", "\u05f2": "\u05d9\u05d9"},  # letter pairs
}

# What else is found by typing a letter or a pair of letters, as long as accents are ignored.
# Some have a condition on what follows, written as in a regular expression.
ALSO_FINDS = {
    "": {
        "ae": "æ",
        "æ": "ae",
        "oe": "œ",
        "œ": "oe",
        "ss": "ß",
        "ll": "l·l",
        "և": "եւ",  # in this order, so that WordIndex.plain() writes all three the same way
        "եվ": "և",
        "եւ": "և",
        **dict(zip("\u05db\u05de\u05e0\u05e4\u05e6", "\u05da\u05dd\u05df\u05e3\u05e5")),  # Hebrew final forms
        "ं": "ँ",
        "ਂ": "ੰ",
        "ੰ": "ਂ",
    },
    "Arabic": {"\u0627": "\u0671", "\u0647": "\u0629", "\u064a": "\u0649"},  # alef, heh, yeh
    "Bengali": {"ত্": "ৎ", "ৎ": "ত্(?![তথনবমযর])"},
    "Danish": {"æ": "ä", "ø": "ö"},
    "Hungarian": {"ö": "ő", "ü": "ű"},
    "Japanese": {
        **{chr(x): chr(x + 0x60) for x in range(0x3041, 0x3097)},  # hiragana finds katakana
        **{chr(x + 0x60): chr(x) for x in range(0x3041, 0x3097)},
    },
    "Malayalam": {"ണ്": "ൺ", "ന്": "ൻ", "ര്": "ർ", "ല്": "ൽ", "ള്": "ൾ"},
    "Norwegian": {"æ": "ä", "ø": "ö"},
    "Pashto": {"\u064a": "\u06cc(?=\\w)", "\u06cc": "\u064a(?=\\w)"},  # two kinds of yeh look alike inside a word
    "Russian": {"ё": "е"},  # most texts, and most words in the list, have a plain е instead
    "Swedish": {"ä": "æ", "ö": "ø"},
    "Tamil": {  # au looks like e and lla
        **{"\u0bc6\u0bb3": "\u0bcc", "\u0bcc": "\u0bc6\u0bb3(?![\u0bbe-\u0bcd])"},
        **{"\u0b92\u0bb3": "\u0b94", "\u0b94": "\u0b92\u0bb3(?![\u0bbe-\u0bcd])"},
    },
    "Vietnamese": {},
}

# The tone mark of an open syllable has two accepted places: hòa and hoà.
for first, second in ["oa", "oe", "uy"]:
    for tone in "\u0300\u0301\u0303\u0309\u0323":
        early, late = normalize("NFC", first + tone + second), normalize("NFC", first + second + tone)
        ALSO_FINDS["Vietnamese"].update({early: late, late: early})
