# Government Scheme AI Assistant

A learning project that answers questions about Indian government schemes using RAG.

**Status:** in progress

## How it works
Scheme text files are split into chunks, embedded with all-MiniLM-L6-v2, searched by meaning, and answered by an LLM through Groq.

## Tech
Python, LangChain, Groq

## Run
1. python -m venv venv
2. venv\Scripts\activate
3. pip install -r requirements.txt
4. Create a .env file with GROQ_API_KEY=your_key
5. python app.py

## Note
Scheme details can change. Check the official links before relying on an answer.
