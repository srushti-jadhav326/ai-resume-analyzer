# AI Resume Analyzer

A web app that compares your resume with a job description.

## Features
- Sign up and log in
- Paste a resume or upload PDF/DOCX
- Match score, calculated in code from matched and missing skills
- Resume lines as proof for matched skills, checked against the resume
- Learning roadmap and interview questions
- History and PDF report

## Built with
Python, Flask, Groq API, SQLAlchemy, PostgreSQL (Supabase), HTML, CSS

## How to run
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python app.py
```
Add your keys to `.env`, then open http://127.0.0.1:5000