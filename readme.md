# Habit Tracker API

A REST API built with FastAPI for tracking daily habits and streaks.

## Features
- Create, view, update and delete habits
- Check in for a day (today by default) and undo a check-in
- Stats: total days, current streak and longest streak
- Input validation with Pydantic and clear error responses

## Run it
```bash
git clone https://github.com/shouvikd48-cmyk/Habit-tracker.git
cd Habit-tracker
pip install -r requirements.txt
python -m uvicorn app:api --reload
```
Then open http://127.0.0.1:8000/docs

## Endpoints
| Method | Path | Description |
|---|---|---|
| POST | /habits | Create a habit |
| GET | /habits | List habits |
| GET | /habits/{id} | Get one habit |
| PATCH | /habits/{id} | Update a habit |
| DELETE | /habits/{id} | Delete a habit |
| POST | /habits/{id}/check | Check in (optional `day`) |
| DELETE | /habits/{id}/check | Undo a check-in |
| GET | /habits/{id}/stats | Streak statistics |

## Notes
Data is stored in memory and resets when the server restarts.
Planned: SQLite storage, tests, user login.
