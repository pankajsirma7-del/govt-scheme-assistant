# Government Scheme AI Assistant

A learning project that answers questions about Indian government schemes using RAG (Retrieval-Augmented Generation).

**Status:** in progress (runs locally)

![App screenshot](screenshot.png)

## Schemes covered
PM-KISAN, Ayushman Bharat PM-JAY and PMJJBY

## How it works
Scheme text files are split into chunks and embedded with all-MiniLM-L6-v2. The closest chunks to your question are sent to an LLM (gpt-oss-120b on Groq), which answers from them and shows the source files.

## Tech
Python, Django, LangChain, Hugging Face, Groq, HTML, CSS, JavaScript

## Run (Windows)
1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. `copy .env.example .env`, then add your keys in `.env`
5. `python manage.py runserver`
6. Open http://127.0.0.1:8000

For the command-line version, run `python app.py`.

## Note
Scheme details can change. Check the official links before relying on an answer.