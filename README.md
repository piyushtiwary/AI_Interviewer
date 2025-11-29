# AI Interviewer

AI Interviewer is a lightweight Flask web application that helps run automated interview flows, accept uploaded job descriptions and audio, and provide an evaluation interface. It bundles a small frontend (templates + static assets) with backend audio utilities located in `backend/audiofunctions.py`.

---

## Quick Links
- Main app entry: `app.py`
- Backend audio helpers: `backend/audiofunctions.py`
- Example upload: `backend/uploads/job_description.txt`
- Templates: `templates/` (index, start, evaluation, contact, projects, resume)
- Static assets: `static/` (`css`, `js`, `assets`)
- Dependencies: `requirements.txt`

---

## Table of contents
- Project overview
- Requirements
- Setup (Windows)
- Run the app
- Project structure
- How it works (high-level)
- Common operations
- Troubleshooting
- Contributing
- License

---

## Project overview

This project provides a simple web UI to start interviews and process audio and job descriptions. The Flask server (`app.py`) serves HTML templates and static files and calls into backend helpers in `backend/audiofunctions.py` to handle audio processing and any other interview-related logic.

The app is intended as a starting point for building an AI-driven interviewer: you can plug in speech-to-text, scoring models, or OpenAI calls into the backend functions.

---

## Requirements
- Python 3.8 or newer
- A virtual environment (recommended)
- Install packages from `requirements.txt`

If you use Windows PowerShell, the included `env/` folder already contains a sample virtual environment. You can create a fresh venv locally if preferred.

---

## Setup (Windows PowerShell)

Open PowerShell in the repository root (`D:\GenAI\AI_Interviewer`) and run:

```powershell
# create venv (skip if using existing env folder)
python -m venv env
# Activate PowerShell script
.\env\Scripts\Activate.ps1
# Install dependencies
pip install -r requirements.txt
```

If you prefer Command Prompt use `env\Scripts\activate.bat`.

Environment variables: create a `.env` at the repo root if your app reads secrets (for example API keys). Example variables the app might use:

```
FLASK_ENV=development
SECRET_KEY=<your-secret>
OPENAI_API_KEY=<your-openai-key>
```

Adjust according to how `app.py` reads configuration.

---

## Run the app

Start the Flask app from the repository root:

```powershell
python app.py
```

By default Flask commonly serves on http://127.0.0.1:5000/ — open that in your browser. If `app.py` configures a different host/port, follow those values.

---

## Project structure

- `app.py` — Flask application / routes and server startup
- `requirements.txt` — pinned Python dependencies
- `env/` — optional virtual environment (do not commit to other repos)
- `backend/`
  - `audiofunctions.py` — audio processing helpers (transcribe, convert, analyze)
  - `uploads/` — persisted uploads (e.g., `job_description.txt`)
- `templates/` — Jinja2 HTML templates
  - `index.html`, `start.html`, `evaluation.html`, `contact.html`, `projects.html`, `resume.html`
- `static/` — static assets
  - `css/styles.css`, `js/scripts.js`, `assets/` (images, icons)

---

## How it works (high-level)

1. User opens the web UI served by Flask.
2. The frontend posts files or user actions to endpoints defined in `app.py`.
3. `app.py` saves uploads to `backend/uploads/` and calls helper functions in `backend/audiofunctions.py` to process audio or analyze job descriptions.
4. Processing results are returned to the frontend and rendered on `evaluation.html` or similar templates.

You can extend `backend/audiofunctions.py` to add real speech-to-text (e.g., OpenAI Whisper, Azure Speech), evaluation models, or scoring heuristics.

---

## Common operations

- Add a dependency:

```powershell
pip install <package>
pip freeze > requirements.txt
```

- Run with debug/reload (if `app.py` supports it) set environment var and run, or use `flask run` if you have `FLASK_APP` configured.

- Uploads are stored under `backend/uploads/` — ensure the running process has write permission to that folder.

---

