import streamlit as st
from src.generator import generate_fake_news
from src.detector import detect_fake_news

st.set_page_config(
    page_title="FakeScope AI",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── Custom CSS ──────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=DM+Mono:ital,wght@0,400;0,500;1,400&display=swap');

html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
    background-color: #0d0d0d;
    color: #f0ede8;
}

.stApp { background-color: #0d0d0d; }

h1, h2, h3 { font-family: 'Syne', sans-serif; font-weight: 800; }

.hero-title {
    font-size: 3.2rem;
    font-weight: 800;
    letter-spacing: -1px;
    line-height: 1.1;
    color: #f0ede8;
}
.hero-accent { color: #ff4444; }
.hero-sub {
    font-family: 'DM Mono', monospace;
    font-size: 0.85rem;
    color: #888;
    margin-top: 0.5rem;
    letter-spacing: 0.05em;
}

.panel {
    background: #141414;
    border: 1px solid #222;
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}
.panel-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.15em;
    color: #555;
    text-transform: uppercase;
    margin-bottom: 0.75rem;
}

.verdict-real {
    background: #0a1f0a;
    border: 1.5px solid #2d6a2d;
    border-radius: 10px;
    padding: 1.2rem 1.5rem;
    color: #5cb85c;
    font-size: 1.5rem;
    font-weight: 800;
}
.verdict-fake {
    background: #1f0a0a;
    border: 1.5px solid #6a2d2d;
    border-radius: 10px;
    padding: 1.2rem 1.5rem;
    color: #ff4444;
    font-size: 1.5rem;
    font-weight: 800;
}
.verdict-uncertain {
    background: #1a1a0a;
    border: 1.5px solid #6a5a2d;
    border-radius: 10px;
    padding: 1.2rem 1.5rem;
    color: #f0c040;
    font-size: 1.5rem;
    font-weight: 800;
}

.score-bar-wrap {
    margin-top: 1rem;
    background: #222;
    border-radius: 6px;
    height: 10px;
    overflow: hidden;
}
.score-bar-fill {
    height: 10px;
    border-radius: 6px;
    transition: width 0.5s ease;
}

.article-box {
    background: #1a1a1a;
    border-left: 3px solid #ff4444;
    border-radius: 0 8px 8px 0;
    padding: 1rem 1.2rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.82rem;
    line-height: 1.7;
    color: #ccc;
    white-space: pre-wrap;
    word-wrap: break-word;
}

div[data-testid="stTextArea"] textarea {
    background-color: #1a1a1a !important;
    color: #f0ede8 !important;
    border: 1px solid #333 !important;
    border-radius: 8px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.84rem !important;
}
div[data-testid="stTextArea"] textarea:focus {
    border-color: #ff4444 !important;
    box-shadow: 0 0 0 2px rgba(255,68,68,0.15) !important;
}
div[data-testid="stTextInput"] input {
    background-color: #1a1a1a !important;
    color: #f0ede8 !important;
    border: 1px solid #333 !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
}

.stButton > button {
    background: #ff4444 !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.9rem !important;
    padding: 0.6rem 1.8rem !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    background: #cc2222 !important;
    transform: translateY(-1px) !important;
}

.stSelectbox > div > div {
    background-color: #1a1a1a !important;
    border-color: #333 !important;
    color: #f0ede8 !important;
}

.divider {
    border: none;
    border-top: 1px solid #222;
    margin: 1.5rem 0;
}
</style>
""", unsafe_allow_html=True)

# ── Header ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-title">Fake<span class="hero-accent">Scope</span> AI</div>
<div class="hero-sub">// GENERATE · DETECT · ANALYSE — POWERED BY LOCAL TRANSFORMERS — NO API KEY NEEDED</div>
""", unsafe_allow_html=True)

st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# ── Tabs ─────────────────────────────────────────────────────────────────────
tab1, tab2 = st.tabs(["🔴  Generate Fake News", "🔍  Detect Fake News"])

# ── Tab 1: Generator ─────────────────────────────────────────────────────────
with tab1:
    st.markdown("<div class='panel-label'>// FAKE ARTICLE GENERATOR</div>", unsafe_allow_html=True)
    st.markdown("""
    <p style='color:#888; font-size:0.85rem; font-family:"DM Mono",monospace;'>
    Uses a local text-generation model (GPT-2) to fabricate news-style content.
    This is a research & awareness tool — understand how fake news is crafted.
    </p>""", unsafe_allow_html=True)

    col1, col2 = st.columns([2, 1])
    with col1:
        topic = st.text_input("Topic / Headline seed", placeholder="e.g. Scientists discover water on Mars")
    with col2:
        style = st.selectbox("Article style", ["Breaking News", "Political", "Health & Science", "Celebrity", "Finance"])

    max_len = st.slider("Article length (tokens)", 80, 300, 150, 10)

    if st.button("⚡ Generate Fake Article", key="gen_btn"):
        if not topic.strip():
            st.warning("Please enter a topic first.")
        else:
            with st.spinner("Generating fabricated content..."):
                article = generate_fake_news(topic, style, max_len)
            st.markdown("<div class='panel-label'>// GENERATED ARTICLE</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='article-box'>{article}</div>", unsafe_allow_html=True)
            st.session_state["generated_article"] = article
            st.success("✅ Article generated. Use the Detect tab to test the detector on this output.")

# ── Tab 2: Detector ──────────────────────────────────────────────────────────
with tab2:
    st.markdown("<div class='panel-label'>// FAKE NEWS DETECTOR</div>", unsafe_allow_html=True)
    st.markdown("""
    <p style='color:#888; font-size:0.85rem; font-family:"DM Mono",monospace;'>
    Uses a fine-tuned DistilBERT model to classify news text as Real or Fake.
    Paste any article, headline, or use a generated article from the other tab.
    </p>""", unsafe_allow_html=True)

    prefill = st.session_state.get("generated_article", "")
    input_text = st.text_area(
        "Paste news article or headline",
        value=prefill,
        height=180,
        placeholder="Paste a news article, paragraph, or headline here..."
    )

    if st.button("🔍 Analyse Article", key="det_btn"):
        if not input_text.strip():
            st.warning("Please paste some text to analyse.")
        else:
            with st.spinner("Running classifier..."):
                result = detect_fake_news(input_text)

            label = result["label"]
            score = result["score"]
            confidence_pct = round(score * 100, 1)

            if label == "REAL":
                st.markdown(f"<div class='verdict-real'>✅ REAL NEWS &nbsp;·&nbsp; {confidence_pct}% confidence</div>", unsafe_allow_html=True)
                bar_color = "#2d9c2d"
            elif label == "FAKE":
                st.markdown(f"<div class='verdict-fake'>🚨 FAKE NEWS &nbsp;·&nbsp; {confidence_pct}% confidence</div>", unsafe_allow_html=True)
                bar_color = "#ff4444"
            else:
                st.markdown(f"<div class='verdict-uncertain'>⚠️ UNCERTAIN &nbsp;·&nbsp; {confidence_pct}% confidence</div>", unsafe_allow_html=True)
                bar_color = "#f0c040"

            st.markdown(f"""
            <div class="score-bar-wrap">
              <div class="score-bar-fill" style="width:{confidence_pct}%; background:{bar_color};"></div>
            </div>
            <p style='color:#555; font-family:"DM Mono",monospace; font-size:0.75rem; margin-top:0.4rem;'>
            Confidence score: {confidence_pct}% &nbsp;|&nbsp; Model: DistilBERT fine-tuned on WELFake dataset
            </p>
            """, unsafe_allow_html=True)

            with st.expander("📊 Raw model output"):
                st.json(result)
