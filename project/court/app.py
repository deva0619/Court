# ===============================
# app.py
# Legal Court Document Summarizer
# ===============================

import sys
import os

# Ensure Python can find sub-packages
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
from summarizer.utils import extract_text_from_pdf
from summarizer.preprocess import preprocess_text
from summarizer.lexsum import lexsum_summary


# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(
    page_title="Legal Court Summarizer",
    page_icon="⚖️",
    layout="centered"
)

st.title("⚖️ Legal Court Document Summarizer")
st.write(
    "Upload a legal court judgment (PDF). "
    "The system uses **LexiSum (LexRank-based extractive summarization)** "
    "to generate an accurate legal summary."
)

# -------------------------------
# File Upload
# -------------------------------
uploaded_file = st.file_uploader(
    "Upload Court Judgment PDF",
    type="pdf"
)

# -------------------------------
# Processing
# -------------------------------
if uploaded_file is not None:
    st.info("Processing document...")

    # Save uploaded PDF temporarily
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    # Extract text
    text = extract_text_from_pdf("temp.pdf")

    if text.strip() == "":
        st.error("❌ No text found in PDF. Please upload a text-based legal document.")
    else:
        # Preprocess text
        original_sentences, cleaned_sentences = preprocess_text(text)

        # Generate summary
        summary = lexsum_summary(
            original_sentences,
            cleaned_sentences,
            summary_size=7
        )

        # -------------------------------
        # Output
        # -------------------------------
        st.subheader("📄 Legal Summary")

        for idx, sentence in enumerate(summary, start=1):
            st.write(f"**{idx}.** {sentence}")

        st.success("✅ Summarization completed successfully!")

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.caption(
    "Built using Python, NLTK, LexRank (LexiSum), and Streamlit | "
    "For academic & educational purposes"
)
