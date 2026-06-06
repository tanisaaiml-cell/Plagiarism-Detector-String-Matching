"""Text preprocessing utilities for the plagiarism detector."""
import re
from typing import List


def read_file(file_path: str) -> str:
    """Read a UTF-8 text file safely."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"File not found: {file_path}") from exc


def clean_text(text: str) -> str:
    """Lowercase text and remove extra symbols while keeping sentence punctuation."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9.?!\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def split_sentences(text: str) -> List[str]:
    """Split text into clean sentence-like units."""
    sentences = re.split(r"[.!?]+", text)
    return [sentence.strip() for sentence in sentences if sentence.strip()]


def tokenize_words(text: str) -> List[str]:
    """Convert text into words/tokens."""
    return re.findall(r"\b\w+\b", text.lower())


def make_ngrams(words: List[str], n: int = 5) -> List[str]:
    """Create phrase windows of n words for phrase-level matching."""
    if len(words) < n:
        return [" ".join(words)] if words else []
    return [" ".join(words[i:i+n]) for i in range(len(words) - n + 1)]
