# 🌍 Language Detector

An NLP-based language detection app that identifies 55+ languages from any input text with confidence scoring.

## Concepts Used
- Statistical language modeling
- Character n-gram frequency profiles
- Naive Bayes classification (under the hood)

## Setup

```bash
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux

pip install -r requirements.txt
streamlit run app.py
```

## Project Structure
```
language_detector/
├── app.py          # Streamlit UI
├── detector.py     # Core NLP logic
├── requirements.txt
└── README.md
```

## Resume Bullet
> Built a multilingual language detector supporting 55+ languages using statistical language modeling and character n-gram profiles, with a Streamlit web interface and real-time confidence scoring.
