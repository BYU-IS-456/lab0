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
    count = text.lower().count(letter.lower())
    return f"{letter!r} appears {count} times in {text!r}"


@tool
def find_words(pattern: str) -> str:
    """Find every English word that fits a pattern. Use * for any number of letters and ? for exactly one unknown letter. Examples: '*ology' finds words that end in ology; 's*y' finds words that start with s and end with y; 'c?t' finds cat, cot and cut."""
    pattern = pattern.lower()
    if not re.fullmatch(r"[a-z?*]+", pattern):
        raise ValueError(f"a pattern can contain only letters, ? and *, but got {pattern!r}")
    regex = re.compile(pattern.replace("?", ".").replace("*", ".*"))
    matches = [word for word in load_words() if regex.fullmatch(word)]

    if not matches:
        return f"No words fit {pattern!r}."
    result = f"{len(matches)} words fit {pattern!r}: {', '.join(matches[:MAX_WORDS])}"
    if len(matches) > MAX_WORDS:
        result += f" (only the first {MAX_WORDS} are shown; use a more specific pattern)"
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
