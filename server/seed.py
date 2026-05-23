#!/usr/bin/env python3
from datetime import date, timedelta

from app import app
from models import Exercise, Workout, WorkoutExercise, db


with app.app_context():
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    push_ups = Exercise(name="Push Ups", category="Strength", equipment_needed=False)
    treadmill = Exercise(name="Treadmill Run", category="Cardio", equipment_needed=True)
    yoga = Exercise(name="Yoga Flow", category="Flexibility", equipment_needed=False)
    squats = Exercise(name="Bodyweight Squats", category="Strength", equipment_needed=False)

    workout_one = Workout(
        date=date.today() - timedelta(days=1),
        duration_minutes=45,
        notes="Upper body and light cardio session.",
    )
    workout_two = Workout(
        date=date.today() - timedelta(days=3),
        duration_minutes=30,
        notes="Mobility and lower body work.",
    )

    db.session.add_all([push_ups, treadmill, yoga, squats, workout_one, workout_two])
    db.session.commit()

    db.session.add_all(
        [
            WorkoutExercise(workout=workout_one, exercise=push_ups, reps=12, sets=3),
            WorkoutExercise(workout=workout_one, exercise=treadmill, duration_seconds=900),
            WorkoutExercise(workout=workout_two, exercise=yoga, duration_seconds=1200),
            WorkoutExercise(workout=workout_two, exercise=squats, reps=15, sets=3),
        ]
    )
    db.session.commit()

    print("Database seeded successfully.")

