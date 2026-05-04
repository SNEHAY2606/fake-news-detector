"""
generator.py
------------
Uses GPT-2 (local, no API key) to generate fake-news-style articles.
The model is downloaded from Hugging Face Hub on first run (~500 MB)
and cached in ~/.cache/huggingface/ for subsequent runs.
"""

import streamlit as st
from transformers import pipeline, set_seed

# Style-specific prompt prefixes
STYLE_PROMPTS = {
    "Breaking News": "BREAKING: ",
    "Political":     "EXCLUSIVE — Political insiders reveal: ",
    "Health & Science": "Scientists are shocked after a new study claims: ",
    "Celebrity":     "Celebrity sources confirm: ",
    "Finance":       "Wall Street in turmoil as reports emerge: ",
}


@st.cache_resource(show_spinner="Loading text-generation model (first run may take a minute)...")
def _load_generator():
    """Load GPT-2 once and cache it across Streamlit reruns."""
    return pipeline(
        "text-generation",
        model="gpt2",
        device=-1,  # CPU — no GPU needed
    )


def generate_fake_news(topic: str, style: str, max_new_tokens: int = 150) -> str:
    """
    Generate a fake news article snippet given a topic and style.

    Parameters
    ----------
    topic : str
        The headline seed / subject matter.
    style : str
        One of the keys in STYLE_PROMPTS.
    max_new_tokens : int
        How many tokens to generate (controls length).

    Returns
    -------
    str
        Generated article text.
    """
    generator = _load_generator()
    prefix = STYLE_PROMPTS.get(style, "")
    prompt = f"{prefix}{topic}."

    set_seed(42)
    outputs = generator(
        prompt,
        max_new_tokens=max_new_tokens,
        num_return_sequences=1,
        do_sample=True,
        temperature=0.9,
        top_k=50,
        top_p=0.95,
        repetition_penalty=1.2,
        pad_token_id=50256,  # GPT-2 EOS token used as pad
    )
    generated = outputs[0]["generated_text"]

    # Clean up: remove excess whitespace
    generated = " ".join(generated.split())
    return generated
