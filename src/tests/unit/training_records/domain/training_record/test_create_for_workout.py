from uuid import uuid4

from src.tests.unit.training_records.domain.training_record.constants import (
    DEFAULT_NAME,
    DEFAULT_TIME_PERIOD,
)
from src.tests.unit.training_records.domain.training_record.factories import (
    make_performed_exercise,
    make_performed_set,
)
from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.domain.value_objects.workout_exercise import WorkoutExercise
from src.training_records.domain.value_objects.workout_reference import WorkoutReference

DEFAULT_WORKOUT_REFERENCE = WorkoutReference(workout_id=1, day_id=1)


def test_success() -> None:
    id = uuid4()
    user_id = uuid4()
    performed_set = make_performed_set()
    exercise_id = 1
    exercise_order = 1
    workout_exercise = WorkoutExercise(
        exercise_id=exercise_id, exercise_order=exercise_order
    )
    performed_exercise = make_performed_exercise(
        exercise_id=exercise_id, exercise_order=exercise_order, sets=[performed_set]
    )

    training_record = TrainingRecord.create_for_workout(
        id=id,
        user_id=user_id,
        workout_reference=DEFAULT_WORKOUT_REFERENCE,
        name=DEFAULT_NAME,
        period=DEFAULT_TIME_PERIOD,
        workout_exercises=[workout_exercise],
        performed_exercises=[performed_exercise],
    )

    assert training_record.id == id
    assert training_record.user_id == user_id
    assert training_record.workout_reference == DEFAULT_WORKOUT_REFERENCE
    assert training_record.name == DEFAULT_NAME
    assert training_record.period == DEFAULT_TIME_PERIOD
    assert len(training_record.exercise_records) == 1
    exercise_record = training_record.exercise_records[0]
    assert exercise_record.exercise_id == workout_exercise.exercise_id
    assert exercise_record.exercise_order == workout_exercise.exercise_order
    assert len(exercise_record.sets) == 1
    set_record = exercise_record.sets[0]
    assert set_record.set_number == performed_set.set_number
    assert set_record.reps == performed_set.reps
    assert set_record.weight == performed_set.weight
    assert set_record.time_for_set_in_seconds == performed_set.time_for_set_in_seconds
