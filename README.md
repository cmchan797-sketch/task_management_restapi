# Task Management REST API
A Python backend project using FastAPI and SQLite.
## Features- Create, view, search, update and delete tasks- Validate request data- Store tasks in SQLite- Swagger API documentation- Automated API tests
## Install
python -m pip install -r requirements.txt
## Run
python -m uvicorn main:app --reload
Open http://127.0.0.1:8000/docs
## Test
python -m pytest -v