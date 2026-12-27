def count_words(text):
    """Return the number of words in *text*.

    Words are separated by whitespace. Leading, trailing, and repeated
    whitespace are ignored, so an empty or all-whitespace string has 0 words.
    """
    return len(text.split())
