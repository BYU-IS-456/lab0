"""The tools the agent can use.

Each tool is an ordinary Python function. The @tool decorator turns it into
something a model can ask for: it reads the function's name, its parameters
and its docstring, and sends them to the model as the tool's description.
The model never runs these functions. It asks for one, and your code runs it.
"""

import re
from pathlib import Path

from langchain_core.tools import tool

WORDS_PATH = Path(__file__).parent / "data" / "words.txt"
MAX_WORDS = 50  # never send the model more words than this

# What each letter is worth in Scrabble. You'll use this in Part 4.
LETTER_POINTS = {
    "a": 1, "b": 3, "c": 3, "d": 2, "e": 1, "f": 4, "g": 2, "h": 4, "i": 1,
    "j": 8, "k": 5, "l": 1, "m": 3, "n": 1, "o": 1, "p": 3, "q": 10, "r": 1,
    "s": 1, "t": 1, "u": 1, "v": 4, "w": 4, "x": 8, "y": 4, "z": 10,
}


def load_words() -> list[str]:
    """Read the word list: about 63,000 English words, lowercase, no names."""
    return WORDS_PATH.read_text(encoding="utf-8").split()


@tool
def count_letters(text: str, letter: str) -> str:
    """Count how many times one letter appears in a word or sentence. Capital and lowercase letters count as the same letter."""
    if len(letter) != 1:
        raise ValueError(f"letter must be exactly one letter, but got {letter!r}")
    if re.search(r"[<>{}*_]", text):  # the model filled in a blank instead of waiting for a word
        raise ValueError(f"{text!r} is a placeholder, not a real word. Find the word first, then call this again with it.")
    count = text.lower().count(letter.lower())
    return f"{letter!r} appears {count} times in {text!r}"


@tool
def find_words(starts_with: str = "", ends_with: str = "") -> str:
    """Find every English word that starts with some letters, ends with some letters, or both. Example: starts_with='cr' and ends_with='yon' finds crayon."""
    start, end = starts_with.lower(), ends_with.lower()
    if not (start + end).isalpha():
        raise ValueError(f"starts_with and ends_with must be letters only, but got {starts_with!r} and {ends_with!r}")
    matches = [word for word in load_words() if word.startswith(start) and word.endswith(end)]

    if not matches:
        return f"No words start with {start!r} and end with {end!r}."
    result = f"Found {len(matches)}: {', '.join(matches[:MAX_WORDS])}"
    if len(matches) > MAX_WORDS:
        result += f" (only the first {MAX_WORDS} are shown; give more letters to narrow it down)"
    return result


@tool
def scrabble_score(word: str) -> str:
    """Work out how many points a word is worth in Scrabble, before any bonus squares."""
    # TODO (Part 4): replace the line below with a real implementation.
    #
    #   1. Make `word` lowercase.
    #   2. Look up each letter in LETTER_POINTS and add up the points.
    #   3. Return a sentence with the word and its score, so the model can tell
    #      which result belongs to which word when it asks for several.
    raise NotImplementedError("scrabble_score is not built yet")


TOOLS = [count_letters, find_words, scrabble_score]
