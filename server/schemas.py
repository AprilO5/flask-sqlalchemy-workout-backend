from marshmallow import Schema, ValidationError, fields, validates, validates_schema


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    category = fields.Str(required=True)
    equipment_needed = fields.Bool(required=True)

    @validates("name")
    def validate_name(self, name):
        if not name or not name.strip():
            raise ValidationError("Exercise name is required.")
        if len(name.strip()) < 3:
            raise ValidationError("Exercise name must be at least 3 characters.")

    @validates("category")
    def validate_category(self, category):
        allowed = ("Cardio", "Strength", "Flexibility", "Balance")
        if category not in allowed:
            raise ValidationError("Category must be Cardio, Strength, Flexibility, or Balance.")


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(dump_only=True)
    exercise_id = fields.Int(dump_only=True)
    reps = fields.Int(allow_none=True)
    sets = fields.Int(allow_none=True)
    duration_seconds = fields.Int(allow_none=True)
    exercise = fields.Nested(ExerciseSchema, dump_only=True)

    @validates_schema
    def validate_activity_data(self, data, **kwargs):
        reps = data.get("reps")
        sets = data.get("sets")
        duration_seconds = data.get("duration_seconds")

        if reps is None and sets is None and duration_seconds is None:
            raise ValidationError("Provide reps, sets, or duration_seconds.")

        for field_name in ("reps", "sets", "duration_seconds"):
            value = data.get(field_name)
            if value is not None and value <= 0:
                raise ValidationError(f"{field_name} must be a positive integer.")


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True)
    notes = fields.Str(allow_none=True)
    workout_exercises = fields.Nested(WorkoutExerciseSchema, many=True, dump_only=True)

    @validates("duration_minutes")
    def validate_duration_minutes(self, duration_minutes):
        if duration_minutes <= 0:
            raise ValidationError("Workout duration must be a positive number of minutes.")

    @validates("notes")
    def validate_notes(self, notes):
        if notes and len(notes) > 500:
            raise ValidationError("Notes must be 500 characters or fewer.")


exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
workout_exercise_schema = WorkoutExerciseSchema()

