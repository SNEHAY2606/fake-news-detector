# 🔍 FakeScope AI — Fake News Generator & Detector

A dual-mode Streamlit application that both **generates** fake-news-style articles (using GPT-2) and **detects** whether a given news article is real or fake (using a fine-tuned DistilBERT model).

Built as part of an IBM internship on Generative AI at Shri Vaishnav Institute of Information Technology, Indore.

> ⚠️ **Ethical Notice**: The generator is built purely for research and awareness. Understanding how fake news is fabricated helps in building better detectors and educating readers.

---

## 🚀 Features

| Feature | Details |
|---|---|
| **Fake Article Generator** | GPT-2 generates news-style text from a topic seed |
| **Fake News Detector** | DistilBERT classifies text as REAL or FAKE with confidence score |
| **No API Key Required** | 100% local inference via Hugging Face Transformers |
| **Style Selection** | Breaking News, Political, Health & Science, Celebrity, Finance |
| **Confidence Bar** | Visual score bar with colour-coded verdict |

---

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **Generator**: [`gpt2`](https://huggingface.co/gpt2) — OpenAI's GPT-2 (local)
- **Detector**: [`mrm8488/bert-tiny-finetuned-fake-news-detection`](https://huggingface.co/mrm8488/bert-tiny-finetuned-fake-news-detection) — fine-tuned on WELFake dataset
- **Framework**: HuggingFace Transformers + PyTorch (CPU)

---

## 📦 Installation

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/fake-news-detector.git
cd fake-news-detector

# 2. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
```

> **First run**: Models are downloaded automatically from Hugging Face Hub (~500 MB for GPT-2, ~17 MB for the detector). They are cached locally after the first download.

---

## 📁 Project Structure

```
fake-news-detector/
├── app.py                  # Main Streamlit application
├── requirements.txt
├── README.md
└── src/
    ├── __init__.py
    ├── generator.py        # GPT-2 based fake article generator
    └── detector.py         # DistilBERT based fake news classifier
```

---

## 🎓 Internship Context

This project was developed as **Capstone Project 4** during a 10-week IBM Generative AI internship. The key learning outcomes covered:

- Text generation with autoregressive language models (GPT-2)
- Text classification with fine-tuned transformer models (BERT family)
- Adversarial AI concepts and responsible use
- Streamlit-based web app development
- Hugging Face Transformers library

---

## 📄 License

MIT License — free to use for educational and research purposes.
