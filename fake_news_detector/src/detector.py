"""
detector.py
-----------
Uses a DistilBERT model fine-tuned for fake-news detection.
Model: mrm8488/bert-tiny-finetuned-fake-news-detection
  - Lightweight (~17 MB) — fast on CPU
  - Fine-tuned on the WELFake dataset (72,134 news articles)
  - Labels: REAL (label_1) / FAKE (label_0)

Downloaded from Hugging Face Hub on first run and cached locally.
No API key required.
"""

import streamlit as st
from transformers import pipeline


@st.cache_resource(show_spinner="Loading fake-news detection model...")
def _load_detector():
    """Load detector pipeline once and cache it across Streamlit reruns."""
    return pipeline(
        "text-classification",
        model="mrm8488/bert-tiny-finetuned-fake-news-detection",
        device=-1,  # CPU
    )


# Map model's internal label names to readable labels
_LABEL_MAP = {
    "LABEL_0": "FAKE",
    "LABEL_1": "REAL",
    # Some versions of this model already use these:
    "FAKE": "FAKE",
    "REAL": "REAL",
}


def detect_fake_news(text: str) -> dict:
    """
    Classify a news article or headline as REAL or FAKE.

    Parameters
    ----------
    text : str
        The article text or headline to classify.

    Returns
    -------
    dict with keys:
        label  : "REAL" | "FAKE" | "UNCERTAIN"
        score  : float  (confidence 0-1)
        raw    : list   (full pipeline output)
    """
    detector = _load_detector()

    # Truncate to 512 tokens worth of text to avoid model limits
    truncated = text[:1800]

    outputs = detector(truncated)
    top = outputs[0]

    raw_label = top["label"]
    label = _LABEL_MAP.get(raw_label, "UNCERTAIN")
    score = top["score"]

    return {
        "label": label,
        "score": round(score, 4),
        "raw_label": raw_label,
        "raw": outputs,
    }
