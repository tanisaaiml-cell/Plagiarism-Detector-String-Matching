"""Naive, KMP, and Rabin-Karp string matching algorithms."""
from typing import List


def naive_search(text: str, pattern: str) -> List[int]:
    """Return all starting positions where pattern appears in text using naive matching."""
    if not pattern or not text or len(pattern) > len(text):
        return []
    positions = []
    for i in range(len(text) - len(pattern) + 1):
        if text[i:i + len(pattern)] == pattern:
            positions.append(i)
    return positions


def build_lps(pattern: str) -> List[int]:
    """Build LPS array for KMP algorithm."""
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps


def kmp_search(text: str, pattern: str) -> List[int]:
    """Return all starting positions where pattern appears in text using KMP."""
    if not pattern or not text or len(pattern) > len(text):
        return []

    lps = build_lps(pattern)
    positions = []
    i = 0  # index for text
    j = 0  # index for pattern

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == len(pattern):
            positions.append(i - j)
            j = lps[j - 1]
        elif i < len(text) and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return positions


def rabin_karp_search(text: str, pattern: str, prime: int = 101) -> List[int]:
    """Return all starting positions where pattern appears in text using Rabin-Karp."""
    if not pattern or not text or len(pattern) > len(text):
        return []

    base = 256
    m = len(pattern)
    n = len(text)
    pattern_hash = 0
    window_hash = 0
    high_order = 1
    positions = []

    for _ in range(m - 1):
        high_order = (high_order * base) % prime

    for i in range(m):
        pattern_hash = (base * pattern_hash + ord(pattern[i])) % prime
        window_hash = (base * window_hash + ord(text[i])) % prime

    for i in range(n - m + 1):
        if pattern_hash == window_hash:
            if text[i:i + m] == pattern:
                positions.append(i)

        if i < n - m:
            window_hash = (
                base * (window_hash - ord(text[i]) * high_order) + ord(text[i + m])
            ) % prime
            if window_hash < 0:
                window_hash += prime

    return positions
