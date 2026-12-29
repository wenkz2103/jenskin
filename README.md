# FastAPI Jenkins Demo

A small FastAPI application for learning GitHub and Jenkins continuous integration.

## Requirements

- Python 3.10 or newer
- Git (for pushing the project to GitHub)

## Run locally on Windows

Open Command Prompt in this project folder:

```bat
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Open these URLs:

- API: http://127.0.0.1:8000/
- Health check: http://127.0.0.1:8000/health
- Interactive API docs: http://127.0.0.1:8000/docs

## Run tests

```bat
.venv\Scripts\python.exe -m pytest -v
```

## Jenkins

The included `Jenkinsfile` is designed for a Windows Jenkins agent with Python installed and the `py` launcher available. Create a Jenkins **Pipeline** job and select **Pipeline script from SCM** after pushing this project to GitHub.

The pipeline checks out the repository, creates a virtual environment, installs dependencies, runs tests, and performs a Python compile check. It does not deploy the app.
