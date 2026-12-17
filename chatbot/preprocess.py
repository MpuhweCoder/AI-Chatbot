"""Text normalisation used before intent classification."""

from __future__ import annotations

import re

# Small stop-word list. Pronouns, negations and question words are intentionally
# kept because they carry intent ("are you a bot", "how", "when", "not").
STOP_WORDS = frozenset("a an the is to of in on at for with and or please just it this that".split())

_TOKEN_RE = re.compile(r"[a-z0-9']+")
_DIGITS_RE = re.compile(r"\b\d{3,}\b")


def normalize(text: str) -> str:
    """Lower-case, mask long numbers and collapse whitespace."""
    text = text.lower().strip()
    text = _DIGITS_RE.sub(" number ", text)
    return re.sub(r"\s+", " ", text)


def tokenize(text: str) -> list[str]:
    """Split text into lower-case word tokens."""
    return _TOKEN_RE.findall(normalize(text))


def light_stem(token: str) -> str:
    """Very small suffix stripper (keeps the project dependency-free)."""
    for suffix in ("ing", "ed", "es", "s"):
        if token.endswith(suffix) and len(token) - len(suffix) >= 3:
            return token[: -len(suffix)]
    return token


def preprocess(text: str) -> str:
    """Return a cleaned, stemmed string suitable for TF-IDF."""
    tokens = [light_stem(t) for t in tokenize(text) if t not in STOP_WORDS]
    return " ".join(tokens)


def extract_order_id(text: str) -> str | None:
    """Return the first 3+ digit number in the text, if any."""
    match = _DIGITS_RE.search(text)
    return match.group(0) if match else None
