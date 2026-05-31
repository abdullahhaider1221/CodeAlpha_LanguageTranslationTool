# 🌍 Task 1 — Language Translation Tool
**CodeAlpha AI Internship**

## Description
A desktop GUI application that translates text between 15+ languages using Google Translate API (via `deep-translator`). Includes copy-to-clipboard and text-to-speech features.

## Features
- 15+ languages supported (Urdu, Arabic, English, Hindi, French, etc.)
- Auto language detection
- Copy translated text to clipboard
- Text-to-Speech (speak translated text)
- Clean dark-themed UI

## How to Run

### 1. Install dependencies
```bash
pip install deep-translator pyttsx3
```

### 2. Run the app
```bash
python app.py
```

## Requirements
- Python 3.8+
- Internet connection (for Google Translate API)

## Libraries Used
| Library | Purpose |
|---|---|
| `deep-translator` | Google Translate API wrapper |
| `pyttsx3` | Text-to-Speech |
| `tkinter` | GUI (built-in with Python) |
