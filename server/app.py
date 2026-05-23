from flask import Flask, jsonify, request
from flask_migrate import Migrate
from marshmallow import ValidationError
from sqlalchemy.exc import IntegrityError

from models import Exercise, Workout, WorkoutExercise, db
from schemas import (
    exercise_schema,
    exercises_schema,
    workout_exercise_schema,
    workout_schema,
    workouts_schema,
)

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

migrate = Migrate(app, db)
db.init_app(app)


def error_response(message, status_code=400):
    return jsonify({"error": message}), status_code


@app.errorhandler(ValidationError)
def handle_marshmallow_error(error):
    return error_response(error.messages, 400)


@app.errorhandler(ValueError)
def handle_value_error(error):
    return error_response(str(error), 400)


@app.errorhandler(IntegrityError)
def handle_integrity_error(error):
    db.session.rollback()
    return error_response("Request violates a database constraint.", 400)


@app.get("/")
def index():
    return jsonify({"message": "Workout API is running."})


@app.get("/workouts")
def get_workouts():
    workouts = Workout.query.order_by(Workout.date.desc()).all()
    return jsonify(workouts_schema.dump(workouts)), 200


@app.get("/workouts/<int:id>")
def get_workout(id):
    workout = Workout.query.get(id)
    if workout is None:
        return error_response("Workout not found.", 404)
    return jsonify(workout_schema.dump(workout)), 200


@app.post("/workouts")
def create_workout():
    data = workout_schema.load(request.get_json() or {})
    workout = Workout(**data)
    db.session.add(workout)
    db.session.commit()
    return jsonify(workout_schema.dump(workout)), 201


@app.delete("/workouts/<int:id>")
def delete_workout(id):
    workout = Workout.query.get(id)
    if workout is None:
        return error_response("Workout not found.", 404)

    db.session.delete(workout)
    db.session.commit()
    return "", 204


@app.get("/exercises")
def get_exercises():
    exercises = Exercise.query.order_by(Exercise.name).all()
    return jsonify(exercises_schema.dump(exercises)), 200


@app.get("/exercises/<int:id>")
def get_exercise(id):
    exercise = Exercise.query.get(id)
    if exercise is None:
        return error_response("Exercise not found.", 404)
    return jsonify(exercise_schema.dump(exercise)), 200


@app.post("/exercises")
def create_exercise():
    data = exercise_schema.load(request.get_json() or {})
    exercise = Exercise(**data)
    db.session.add(exercise)
    db.session.commit()
    return jsonify(exercise_schema.dump(exercise)), 201


@app.delete("/exercises/<int:id>")
def delete_exercise(id):
    exercise = Exercise.query.get(id)
    if exercise is None:
        return error_response("Exercise not found.", 404)

    db.session.delete(exercise)
    db.session.commit()
    return "", 204


@app.post("/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises")
def add_exercise_to_workout(workout_id, exercise_id):
    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if workout is None:
        return error_response("Workout not found.", 404)
    if exercise is None:
        return error_response("Exercise not found.", 404)

    data = workout_exercise_schema.load(request.get_json() or {})
    workout_exercise = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=exercise.id,
        **data,
    )
    db.session.add(workout_exercise)
    db.session.commit()
    return jsonify(workout_exercise_schema.dump(workout_exercise)), 201


if __name__ == "__main__":
    app.run(port=5555, debug=True)

