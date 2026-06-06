"""Core plagiarism detection logic."""
from typing import Callable, Dict, List
from src.preprocess import clean_text, split_sentences, tokenize_words, make_ngrams
from src.algorithms import naive_search, kmp_search, rabin_karp_search

ALGORITHMS: Dict[str, Callable[[str, str], List[int]]] = {
    "naive": naive_search,
    "kmp": kmp_search,
    "rabin-karp": rabin_karp_search,
}


def choose_algorithm(name: str) -> Callable[[str, str], List[int]]:
    normalized = name.lower().strip()
    if normalized not in ALGORITHMS:
        raise ValueError(f"Unknown algorithm: {name}. Choose from {list(ALGORITHMS.keys())}")
    return ALGORITHMS[normalized]


def calculate_similarity(matched_words: int, total_words: int) -> float:
    if total_words == 0:
        return 0.0
    return round((matched_words / total_words) * 100, 2)


def detect_plagiarism(original_text: str, submitted_text: str, algorithm_name: str = "kmp", ngram_size: int = 5) -> Dict:
    """Detect exact phrase matches and return a detailed result dictionary."""
    original_clean = clean_text(original_text)
    submitted_clean = clean_text(submitted_text)
    search = choose_algorithm(algorithm_name)

    submitted_words = tokenize_words(submitted_clean)
    submitted_ngrams = make_ngrams(submitted_words, ngram_size)

    matched_phrases = []
    matched_word_indexes = set()

    for index, phrase in enumerate(submitted_ngrams):
        positions = search(original_clean, phrase)
        if positions:
            matched_phrases.append({
                "phrase": phrase,
                "submitted_ngram_index": index,
                "original_positions": positions,
                "word_count": len(phrase.split())
            })
            for word_index in range(index, min(index + ngram_size, len(submitted_words))):
                matched_word_indexes.add(word_index)

    matched_words = len(matched_word_indexes)
    total_words = len(submitted_words)
    plagiarism_percentage = calculate_similarity(matched_words, total_words)

    original_sentences = split_sentences(original_clean)
    submitted_sentences = split_sentences(submitted_clean)
    copied_sentences = []
    for sentence in submitted_sentences:
        if len(sentence.split()) >= 4 and search(original_clean, sentence):
            copied_sentences.append(sentence)

    return {
        "algorithm": algorithm_name,
        "ngram_size": ngram_size,
        "original_clean": original_clean,
        "submitted_clean": submitted_clean,
        "original_sentences": original_sentences,
        "submitted_sentences": submitted_sentences,
        "matched_phrases": matched_phrases,
        "copied_sentences": copied_sentences,
        "matched_words": matched_words,
        "total_words": total_words,
        "plagiarism_percentage": plagiarism_percentage,
        "unique_matched_phrase_count": len({item["phrase"] for item in matched_phrases}),
    }


def highlight_matches(submitted_text: str, matched_phrases: List[Dict]) -> str:
    """Highlight matched phrases in submitted text for HTML reports."""
    highlighted = clean_text(submitted_text)
    unique_phrases = sorted({item["phrase"] for item in matched_phrases}, key=len, reverse=True)
    for phrase in unique_phrases:
        highlighted = highlighted.replace(
            phrase,
            f"<mark>{phrase}</mark>"
        )
    return highlighted
