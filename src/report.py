"""Report generation utilities."""
from datetime import datetime
from pathlib import Path
from typing import Dict
from src.detector import highlight_matches


def generate_text_report(result: Dict, output_path: str) -> None:
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("PLAGIARISM DETECTION REPORT\n")
        file.write("=" * 60 + "\n")
        file.write(f"Generated at: {datetime.now()}\n")
        file.write(f"Algorithm used: {result['algorithm']}\n")
        file.write(f"N-gram size: {result['ngram_size']}\n")
        file.write(f"Total submitted words: {result['total_words']}\n")
        file.write(f"Matched words: {result['matched_words']}\n")
        file.write(f"Plagiarism percentage: {result['plagiarism_percentage']}%\n")
        file.write(f"Unique matched phrases: {result['unique_matched_phrase_count']}\n\n")

        file.write("COPIED SENTENCES\n")
        file.write("-" * 60 + "\n")
        if result["copied_sentences"]:
            for index, sentence in enumerate(result["copied_sentences"], start=1):
                file.write(f"{index}. {sentence}\n")
        else:
            file.write("No fully copied sentence detected.\n")

        file.write("\nMATCHED PHRASES\n")
        file.write("-" * 60 + "\n")
        for index, item in enumerate(result["matched_phrases"][:100], start=1):
            file.write(f"{index}. {item['phrase']} | positions: {item['original_positions']}\n")


def generate_html_report(result: Dict, submitted_text: str, output_path: str) -> None:
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    highlighted = highlight_matches(submitted_text, result["matched_phrases"])
    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Plagiarism Report</title>
    <style>
        body {{ background: #050510; color: #f5f7ff; font-family: Arial, sans-serif; padding: 30px; }}
        .card {{ background: #111827; border: 1px solid #334155; border-radius: 18px; padding: 22px; margin: 18px 0; box-shadow: 0 0 25px rgba(0,255,255,0.08); }}
        h1 {{ color: #38bdf8; }}
        h2 {{ color: #f472b6; }}
        .score {{ font-size: 42px; color: #facc15; font-weight: bold; }}
        mark {{ background: #facc15; color: #111827; padding: 2px 5px; border-radius: 5px; }}
        .tag {{ display: inline-block; background: #312e81; color: #c4b5fd; padding: 8px 12px; border-radius: 999px; margin: 4px; }}
        pre {{ white-space: pre-wrap; line-height: 1.7; }}
    </style>
</head>
<body>
    <h1>Plagiarism Detection Report</h1>
    <div class="card">
        <div class="score">{result['plagiarism_percentage']}%</div>
        <p>Algorithm: <b>{result['algorithm'].upper()}</b></p>
        <p>Total Words: {result['total_words']} | Matched Words: {result['matched_words']} | N-gram: {result['ngram_size']}</p>
    </div>
    <div class="card">
        <h2>Highlighted Submitted Content</h2>
        <pre>{highlighted}</pre>
    </div>
    <div class="card">
        <h2>Copied Sentences</h2>
        {''.join(f'<p class="tag">{sentence}</p>' for sentence in result['copied_sentences']) if result['copied_sentences'] else '<p>No fully copied sentence detected.</p>'}
    </div>
</body>
</html>
"""
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(html)
