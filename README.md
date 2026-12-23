
  

# WordsPy

  

  

A Python library that allows developers to retrieve millions of words for the requested language with just one line of code.

  

  

![WordsPy](https://raw.githubusercontent.com/eymenefealtun/WordsPy/main/RepoResources/WordsPyIcon.png)

  

  

[![PyPi](https://img.shields.io/pypi/v/wordspy)](https://pypi.org/project/wordspy/) [![Downloads](https://img.shields.io/pypi/dm/wordspy)](https://pypi.org/project/wordspy)

  
## Important Note:
Via this library, you are going to be sending a GET request to the [all-words-in-all-languages](https://github.com/eymenefealtun/all-words-in-all-languages).
  

## Install

WordsPy can be installed using the pip command.

```

pip install WordsPy

```

  

## Example

```python

import WordsPy as Wp

english_language = Wp.English()

english_words = english_language.get_all_words() # return all the available words in the language

random_english_words = Wp.get_random_words(english_words, 5) # return 5 random words from the list

```

  

## Search

```python

turkish_language = Wp.Turkish()

turkish_language.search(starts_with="ka", length=5) # words with 5 letters that start with "ka"

turkish_language.search(pattern="k.t.p") # kitap, kutup, kâtip... a dot is any one letter

turkish_language.search(contains="deniz", max_length=8) # a word has to fit everything that is given

turkish_language.search(ends_with="lik", min_length=5, max_length=6)

```

It follows the rules of each language:

* Capital letters make no difference.

* An accent can be left out: `a` also finds `â`. One that you type has to be there, unless no word fits. Use `ignore_accents=False` to always compare accents.

* Letters of the alphabet of the language are not accented letters: `o` does not find `ö` in Turkish, but it does in French.

* Letters are counted as they are read: `हिन्दी` has 2.

Every list is in one script, so search in that one: Serbian is in Cyrillic, Chinese in simplified characters.

The first search downloads the list, and the next ones on the same object use it again.

  

## Check a word

```python

turkish_language.has_word("Kitap") # True

turkish_language.has_word("kitapp") # False

```

Letters are compared as in the search. Accents make no difference, unless you use `ignore_accents=False`.

The first check prepares the list, which takes a few seconds for the longest ones. After that you get the answer at once.

  

## Save the lists

Your program downloads its lists again every time it starts. With `use_cache` they are saved on the computer or server that runs it, and the next start reads them from there. Call it once, before you use a language:

```python

Wp.use_cache() # saves the lists in ~/.cache/wordspy

Wp.use_cache("/data/words") # or in a folder of your choice

```

* It is off unless you call it.

* A saved list is downloaded again only when it has changed. Without an internet connection the saved one is used.

* If a list cannot be saved, for example in a read-only folder, you get a warning and everything else works as usual.

* Turkish takes 9 MB, all languages together take 200 MB.

  

## Available languages

[All words in all languages](https://github.com/eymenefealtun/all-words-in-all-languages)

Every language is a class with its English name, written without spaces: `Wp.Turkish()`, `Wp.HaitianCreole()`, `Wp.ScotsGaelic()`.

You can also get a language by its code:

```python

turkish_language = Wp.get_language("tr") # the same as Wp.Turkish()

Wp.get_all_languages() # all codes and names: {'af': 'Afrikaans', 'am': 'Amharic', 'ar': 'Arabic', ...}

```

These are the codes of ISO 639 with two or three letters, such as `tr` and `tur`. `tr-TR` and `Turkish` work as well.

The word lists keep the license of the source they come from. See [NOTICE.md](https://github.com/eymenefealtun/all-words-in-all-languages/blob/main/NOTICE.md) before using a list in a product.

  
  

## How to contribute?

1. [Fork](https://github.com/eymenefealtun/WordsPy/fork) the repository.

2. Make changes.

3. Submit a pull request.

  

## How to support?

* [Buy me a coffee](https://www.buymeacoffee.com/altuneymenefe)

or

* Bitcoin: 19di2VDYV9cNrvrsqhZJeT8yXqwuRZ5PGx
