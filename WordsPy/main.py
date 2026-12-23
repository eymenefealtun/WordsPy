import random


def get_random_words(source, number_of_words):
    size = len(source)

    if number_of_words <= size:
        indexes = random.sample(range(size), max(number_of_words, 0))
    elif size == 0:
        raise ValueError("cannot pick a random word from an empty list")
    else:
        # More words than the list holds, so repeats cannot be avoided.
        indexes = random.choices(range(size), k=number_of_words)

    return [source[i] for i in indexes]


def get_random_word(source):
    return get_random_words(source, 1)[0]
