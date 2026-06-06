# Plagiarism Detector Using String Matching Algorithms

A DSA-based plagiarism detection project that compares an original document and a submitted document using **Naive String Matching**, **KMP Algorithm**, **Rabin-Karp Algorithm**, **Hashing**, and **Sliding Window N-grams**.

This project includes:

- Command-line interface
- Black-background colorful Streamlit UI
- Matched phrase detection
- Plagiarism percentage calculation
- Highlighted matched content
- Text report generation
- HTML report generation
- Similarity visualization chart

---

## Problem Statement

In colleges, universities, EdTech platforms, publishers, and content platforms, it is important to check whether submitted content is original or copied. Manual checking takes time and can miss copied sections. This project solves that problem by comparing documents using string matching algorithms.

---

## DSA Concepts Used

| Concept | Use |
|---|---|
| String Matching | Finds copied phrases in text |
| KMP Algorithm | Efficient pattern searching using LPS array |
| Rabin-Karp Algorithm | Uses rolling hash for pattern matching |
| Hashing | Helps compare text patterns efficiently |
| Sliding Window | Creates phrase-level n-grams |
| Array/List | Stores tokens, matches, positions |
| Set | Stores matched word indexes uniquely |
| File Handling | Reads documents and generates reports |

---

## Algorithms

### 1. Naive String Matching
Checks every possible position in the original text for a pattern. Easy but slower for large text.

### 2. KMP Algorithm
Uses an LPS array to avoid rechecking characters. Better for repeated pattern matching.

### 3. Rabin-Karp Algorithm
Uses rolling hash values to compare patterns faster. Useful when searching many patterns.

---

## Folder Structure

```text
Plagiarism-Detector-String-Matching/
│
├── documents/          # Original and submitted sample documents
├── src/                # Modular source code
├── outputs/            # Terminal reports and charts
├── images/             # Screenshots for GitHub README
├── reports/            # HTML report output
├── docs/               # Explanation documents
├── README.md           # GitHub documentation
├── requirements.txt    # Python dependencies
├── .gitignore          # Files ignored by Git
├── app.py              # Streamlit UI
└── main.py             # CLI runner
```

---

## Installation

### Windows

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## Run CLI Version

```bash
python main.py --original documents/original.txt --submitted documents/submitted.txt --algorithm kmp --ngram 5
```

Try Rabin-Karp:

```bash
python main.py --algorithm rabin-karp --ngram 5
```

Try Naive Search:

```bash
python main.py --algorithm naive --ngram 5
```

---

## Run UI Version

```bash
streamlit run app.py
```

The app opens in your browser. Paste original and submitted text, choose an algorithm, and click **Detect Plagiarism**.

---

## Sample Output

```text
================ PLAGIARISM DETECTOR ================
Algorithm Used        : KMP
N-gram Size           : 5
Total Submitted Words : 46
Matched Words         : 35
Plagiarism Percentage : 76.09%
Unique Matched Phrases: 25
Text report saved at : outputs/plagiarism_report.txt
HTML report saved at : reports/plagiarism_report.html
Chart saved at       : outputs/similarity_chart.png
=====================================================
```

---

## Screenshots to Add

Save screenshots inside the `images/` folder:

1. Project folder structure
2. Original document
3. Submitted document
4. CLI output
5. Streamlit dashboard
6. Highlighted matched content
7. Similarity chart
8. HTML report
9. GitHub repository preview

---

## Learning Outcomes

After completing this project, you can explain:

- How plagiarism detection works
- Why preprocessing is needed
- How KMP improves string searching
- How Rabin-Karp uses hashing
- How sliding window phrase matching works
- How similarity percentage is calculated
- How to create GitHub-ready DSA projects

---

## Future Improvements

- Add PDF/DOCX file support
- Add cosine similarity
- Add TF-IDF comparison
- Add database storage
- Add login system
- Deploy the Streamlit app

---

## Author

Tanisa Das
