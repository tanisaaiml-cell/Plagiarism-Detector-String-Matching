"""Streamlit UI for Plagiarism Detector."""
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.detector import detect_plagiarism, highlight_matches

st.set_page_config(page_title="Plagiarism Detector", page_icon="🔍", layout="wide")

st.markdown(
    """
    <style>
    .stApp { background: radial-gradient(circle at top, #111827 0%, #050510 45%, #000000 100%); color: #ffffff; }
    h1 { color: #38bdf8; text-shadow: 0 0 15px rgba(56,189,248,0.4); }
    h2, h3 { color: #f472b6; }
    .metric-card {
        background: linear-gradient(135deg, #111827, #1e1b4b);
        padding: 22px;
        border-radius: 18px;
        border: 1px solid #334155;
        box-shadow: 0 0 30px rgba(168,85,247,0.12);
        text-align: center;
    }
    .metric-value { font-size: 42px; font-weight: 800; color: #facc15; }
    .metric-label { color: #cbd5e1; font-size: 16px; }
    mark { background: #facc15; color: #111827; padding: 2px 5px; border-radius: 4px; }
    .matched-box { background: #111827; padding: 15px; border-radius: 12px; border-left: 5px solid #38bdf8; margin: 8px 0; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🔍 Plagiarism Detector Using String Matching Algorithms")
st.write("A DSA-based academic integrity tool using Naive Search, KMP, Rabin-Karp, Hashing, and Sliding Window phrase matching.")

with st.sidebar:
    st.header("⚙️ Settings")
    algorithm = st.selectbox("Choose Algorithm", ["kmp", "rabin-karp", "naive"])
    ngram_size = st.slider("Phrase window / N-gram size", 3, 10, 5)
    st.info("Tip: Smaller n-gram catches more matches. Larger n-gram catches stricter copied phrases.")

col1, col2 = st.columns(2)
with col1:
    st.subheader("📄 Original Document")
    original_input = st.text_area("Paste original/reference text", height=270, value="Artificial intelligence is a branch of computer science that creates systems capable of learning and decision making. Graph algorithms are used in navigation systems to find shortest paths. String matching algorithms help compare text efficiently.")
with col2:
    st.subheader("📝 Submitted Document")
    submitted_input = st.text_area("Paste submitted text", height=270, value="Artificial intelligence is a branch of computer science that creates systems capable of learning and decision making. String matching algorithms help compare text efficiently. Students should understand algorithms deeply.")

if st.button("🚀 Detect Plagiarism", use_container_width=True):
    result = detect_plagiarism(original_input, submitted_input, algorithm, ngram_size)

    st.markdown("---")
    a, b, c, d = st.columns(4)
    with a:
        st.markdown(f"<div class='metric-card'><div class='metric-value'>{result['plagiarism_percentage']}%</div><div class='metric-label'>Plagiarism</div></div>", unsafe_allow_html=True)
    with b:
        st.markdown(f"<div class='metric-card'><div class='metric-value'>{result['matched_words']}</div><div class='metric-label'>Matched Words</div></div>", unsafe_allow_html=True)
    with c:
        st.markdown(f"<div class='metric-card'><div class='metric-value'>{result['total_words']}</div><div class='metric-label'>Total Words</div></div>", unsafe_allow_html=True)
    with d:
        st.markdown(f"<div class='metric-card'><div class='metric-value'>{result['unique_matched_phrase_count']}</div><div class='metric-label'>Matched Phrases</div></div>", unsafe_allow_html=True)

    st.subheader("📊 Visualization")
    chart_col1, chart_col2 = st.columns(2)
    with chart_col1:
        chart_data = pd.DataFrame({
            "Type": ["Matched / Plagiarized", "Unique"],
            "Percentage": [result["plagiarism_percentage"], 100 - result["plagiarism_percentage"]]
        })
        st.bar_chart(chart_data, x="Type", y="Percentage")
    with chart_col2:
        fig, ax = plt.subplots(figsize=(5, 4))
        ax.pie([result["plagiarism_percentage"], 100 - result["plagiarism_percentage"]], labels=["Matched", "Unique"], autopct="%1.1f%%")
        ax.set_title("Content Similarity")
        st.pyplot(fig)

    st.subheader("✨ Highlighted Matched Content")
    highlighted_html = highlight_matches(submitted_input, result["matched_phrases"])
    st.markdown(f"<div class='matched-box'>{highlighted_html}</div>", unsafe_allow_html=True)

    st.subheader("🧩 Top Matched Phrases")
    if result["matched_phrases"]:
        for item in result["matched_phrases"][:20]:
            st.markdown(f"<div class='matched-box'>🔹 {item['phrase']}</div>", unsafe_allow_html=True)
    else:
        st.success("No strong exact phrase match found.")

    st.subheader("📌 Copied Sentences")
    if result["copied_sentences"]:
        for sentence in result["copied_sentences"]:
            st.warning(sentence)
    else:
        st.info("No fully copied sentence detected.")
