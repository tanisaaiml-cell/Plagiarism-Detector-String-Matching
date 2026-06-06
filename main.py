"""Command-line interface for Plagiarism Detector Using String Matching Algorithms."""
import argparse
from pathlib import Path

from src.preprocess import read_file
from src.detector import detect_plagiarism
from src.report import generate_text_report, generate_html_report
from src.visualization import save_similarity_chart


def main() -> None:
    parser = argparse.ArgumentParser(description="Plagiarism Detector using Naive, KMP, and Rabin-Karp algorithms")
    parser.add_argument("--original", default="documents/original.txt", help="Path to original/reference document")
    parser.add_argument("--submitted", default="documents/submitted.txt", help="Path to submitted document")
    parser.add_argument("--algorithm", default="kmp", choices=["naive", "kmp", "rabin-karp"], help="String matching algorithm")
    parser.add_argument("--ngram", type=int, default=5, help="Phrase window size for matching")
    args = parser.parse_args()

    original_text = read_file(args.original)
    submitted_text = read_file(args.submitted)

    result = detect_plagiarism(
        original_text=original_text,
        submitted_text=submitted_text,
        algorithm_name=args.algorithm,
        ngram_size=args.ngram,
    )

    Path("outputs").mkdir(exist_ok=True)
    Path("reports").mkdir(exist_ok=True)

    text_report_path = "outputs/plagiarism_report.txt"
    html_report_path = "reports/plagiarism_report.html"
    chart_path = "outputs/similarity_chart.png"

    generate_text_report(result, text_report_path)
    generate_html_report(result, submitted_text, html_report_path)
    save_similarity_chart(result["plagiarism_percentage"], chart_path)

    print("\n================ PLAGIARISM DETECTOR ================")
    print(f"Algorithm Used        : {result['algorithm'].upper()}")
    print(f"N-gram Size           : {result['ngram_size']}")
    print(f"Total Submitted Words : {result['total_words']}")
    print(f"Matched Words         : {result['matched_words']}")
    print(f"Plagiarism Percentage : {result['plagiarism_percentage']}%")
    print(f"Unique Matched Phrases: {result['unique_matched_phrase_count']}")
    print("-----------------------------------------------------")
    print("Top matched phrases:")
    for item in result["matched_phrases"][:10]:
        print(f"- {item['phrase']}")
    print("-----------------------------------------------------")
    print(f"Text report saved at : {text_report_path}")
    print(f"HTML report saved at : {html_report_path}")
    print(f"Chart saved at       : {chart_path}")
    print("=====================================================\n")


if __name__ == "__main__":
    main()
