
from fastapi import FastAPI
from pathlib import Path
from jobfeed.feed import load, search

app = FastAPI(title="BEEP Job Feed API", version="1.0.0")

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"

jobs = load(DATA_PATH)

@app.get("/")
def home():
    return {"message": "Welcome to BEEP Job Feed API"}

@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True
):
    return search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )
