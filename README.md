
# BEEP Job Feed API

A Python and FastAPI backend developed for the BEEP Engineering Hiring Task.

## Features

- Case-insensitive city normalization
- Correct minimum experience calculation
- Duplicate job removal
- City and job title filtering
- Fresher-only filtering by default
- Newest-first sorting
- REST API with Swagger documentation

## Tech Stack

- Python 3.12
- FastAPI
- Uvicorn
- Pytest
- JSON

## Installation

pip install -r requirements.txt

## Run the Application

python -m uvicorn main:app --reload

## API Endpoints

| Endpoint | Description |
|---|---|
| GET / | Welcome message |
| GET /jobs | All fresher jobs |
| GET /jobs?city=Pune | Filter by city |
| GET /jobs?q=analyst | Filter by job title |
| GET /jobs?city=Pune&q=analyst | Combined search |
| GET /jobs?fresher_only=false | All experience levels |

## API Documentation

http://127.0.0.1:8000/docs

## Run Tests

python -m pytest -q

## Results

- Original dataset: 325 job posts
- Unique fresher jobs: 164
- Original tests: 3 passed
- Original test files remain unchanged.

## Limitations

- Uses a static fictional JSON dataset.
- Retains the first occurrence of duplicate jobs.
- Hidden tests have not been verified.
