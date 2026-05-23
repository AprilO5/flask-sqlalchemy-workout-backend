# Flask SQLAlchemy Workout Application Backend

This project is a Flask backend API for tracking workouts and the exercises connected to each workout. It uses SQLAlchemy models, relationship tables, Marshmallow schemas, database constraints, model validations, schema validations, and REST-style routes.

## Features

- Create, view, and delete workouts.
- Create, view, and delete exercises.
- Add an exercise to a workout with reps, sets, or duration data.
- Serialize workout details with associated exercise data.
- Validate incoming request data before saving it to the database.

## Models

- `Exercise`: stores an exercise name, category, and whether equipment is needed.
- `Workout`: stores the workout date, duration in minutes, and notes.
- `WorkoutExercise`: join table that connects workouts and exercises and stores reps, sets, and duration seconds.

## Installation

```bash
pipenv install
pipenv shell
```

You can also use `requirements.txt`:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Database Setup

From the `server` folder:

```bash
flask db init
flask db migrate -m "create workout api tables"
flask db upgrade head
python seed.py
```

For a quick local reset without migrations, you can run:

```bash
python - <<'PY'
from app import app
from models import db
with app.app_context():
    db.drop_all()
    db.create_all()
PY
python seed.py
```

## Running the Server

From the `server` folder:

```bash
flask run --port=5555
```

The API will be available at `http://127.0.0.1:5555`.

## Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/workouts` | List all workouts. |
| GET | `/workouts/<id>` | Show one workout with associated exercises. |
| POST | `/workouts` | Create a workout. |
| DELETE | `/workouts/<id>` | Delete a workout. |
| GET | `/exercises` | List all exercises. |
| GET | `/exercises/<id>` | Show one exercise. |
| POST | `/exercises` | Create an exercise. |
| DELETE | `/exercises/<id>` | Delete an exercise. |
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout with reps, sets, or duration. |

## Example Requests

Create a workout:

```bash
curl -X POST http://127.0.0.1:5555/workouts \
  -H "Content-Type: application/json" \
  -d '{"date":"2026-05-23","duration_minutes":45,"notes":"Leg day"}'
```

Create an exercise:

```bash
curl -X POST http://127.0.0.1:5555/exercises \
  -H "Content-Type: application/json" \
  -d '{"name":"Lunges","category":"Strength","equipment_needed":false}'
```

Add an exercise to a workout:

```bash
curl -X POST http://127.0.0.1:5555/workouts/1/exercises/1/workout_exercises \
  -H "Content-Type: application/json" \
  -d '{"reps":12,"sets":3}'
```

## Validations and Constraints

- Exercise names are required, unique, and at least 3 characters.
- Exercise categories must be `Cardio`, `Strength`, `Flexibility`, or `Balance`.
- Workout dates are required and cannot be in the future.
- Workout durations must be positive.
- Workout notes must be 500 characters or fewer.
- WorkoutExercise records require at least one of `reps`, `sets`, or `duration_seconds`.
- Reps, sets, and duration seconds must be positive when provided.
- A workout cannot contain the same exercise twice.

