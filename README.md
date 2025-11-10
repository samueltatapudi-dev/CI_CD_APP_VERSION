# CI_CD_APP_VERSION

Simple Flask web app to log workouts by category (Warm-up, Workout, Cool-down) and view a summary.

## Requirements
- Python 3.10+

## Quickstart (Windows PowerShell)
1. Create a virtual environment
   - `python -m venv .venv`
2. Activate the environment
   - `.\.venv\Scripts\Activate.ps1`
3. Install dependencies
   - `pip install --upgrade pip`
   - `pip install -r requirements.txt`
4. Run the app
   - `python app.py`
   - Open `http://127.0.0.1:5000` in your browser

## Environment Variables
- `SECRET_KEY` (optional): Flask secret key. Defaults to `dev` if not provided.

## Project Structure
- `app.py` — Flask application
- `templates/` — HTML templates (`index.html`, `summary.html`)
- `requirements.txt` — Python dependencies

## Git Remote
This repository can be connected to: `https://github.com/samueltatapudi-dev/CI_CD_APP_VERSION`.
If not already linked, run:

```
git init
git branch -M main
git remote add origin https://github.com/samueltatapudi-dev/CI_CD_APP_VERSION
git add app.py templates requirements.txt README.md
git commit -m "Initial commit"
git push -u origin main
```

If push prompts for authentication, use a GitHub Personal Access Token.

