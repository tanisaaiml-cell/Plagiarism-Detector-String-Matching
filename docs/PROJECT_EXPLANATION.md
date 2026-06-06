# Project Explanation

## Simple Explanation
A plagiarism detector compares an original document with a submitted document. If many phrases or sentences are the same, the system marks that content as copied and calculates a plagiarism percentage.

## Technical Explanation
This project preprocesses text, converts it into sentence and word tokens, creates sliding-window phrase n-grams, and searches those phrases in the original document using string matching algorithms such as Naive Search, KMP, and Rabin-Karp.

## Workflow
input documents → text preprocessing → string matching → similarity calculation → plagiarism percentage → highlighted matched content → final report

## DSA Concepts
- Strings
- Arrays/lists
- Hashing
- Sliding window
- KMP prefix/LPS table
- Rabin-Karp rolling hash
- File handling
- Time complexity analysis
