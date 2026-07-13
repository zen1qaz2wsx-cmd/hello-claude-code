"""Small collection of string utility functions."""


def reverse_words(text):
    """Reverse the order of words in a sentence."""
    return " ".join(reversed(text.split()))


def is_palindrome(text):
    """Return True if text reads the same forwards and backwards, ignoring case and spaces."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]


def count_vowels(text):
    """Count the number of vowels (a, e, i, o, u) in text, case-insensitive."""
    return sum(1 for ch in text.lower() if ch in "aeiou")
