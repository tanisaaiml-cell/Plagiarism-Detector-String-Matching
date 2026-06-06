"""Visualization helper for CLI and Streamlit UI."""
from pathlib import Path
import matplotlib.pyplot as plt


def save_similarity_chart(plagiarism_percentage: float, output_path: str) -> None:
    """Save a simple chart comparing plagiarized vs unique content."""
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    unique_percentage = max(0, 100 - plagiarism_percentage)
    labels = ["Matched / Plagiarized", "Unique"]
    values = [plagiarism_percentage, unique_percentage]

    plt.figure(figsize=(7, 5))
    plt.bar(labels, values)
    plt.title("Plagiarism Similarity Result")
    plt.ylabel("Percentage")
    plt.ylim(0, 100)
    for i, value in enumerate(values):
        plt.text(i, value + 2, f"{value:.2f}%", ha="center")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
