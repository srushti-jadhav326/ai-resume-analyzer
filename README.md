# AI Resume Analyzer

A Flask app that compares a resume with a job description and returns a match score,
matched and missing skills, a learning roadmap and interview questions.

## Features
- Sign up and log in with hashed passwords
- Paste a resume or upload a PDF/DOCX
- Analysis using the OpenAI API
- History of past analyses and a PDF report

## Run it
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # Windows: copy .env.example .env
python app.py
```
Fill in `.env` before starting, then open http://127.0.0.1:5000.

## Test
```bash
pip install pytest
pytest
```
