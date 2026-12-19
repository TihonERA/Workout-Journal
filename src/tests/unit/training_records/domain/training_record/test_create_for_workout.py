from uuid import uuid4

import pytest

from src.tests.unit.training_records.domain.training_record.constants import (
    DEFAULT_NAME,
    DEFAULT_TIME_PERIOD,
    DEFAULT_TITLE_NAME,
)
from src.tests.unit.training_records.factories import (
    make_performed_exercise,
    make_performed_set,
)
from src.training_records.domain.exceptions.training_record import (
    WorkoutExerciseMismatchErrorError,
)
from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.domain.value_objects.performed_exercise import (
    PerformedExercise,
)
from src.training_records.domain.value_objects.workout_exercise import WorkoutExercise
from src.training_records.domain.value_objects.workout_reference import WorkoutReference

DEFAULT_WORKOUT_REFERENCE = WorkoutReference(workout_id=1, day_id=1)


def make_workout_exercise(
    exercise_id: int = 1, exercise_order: int = 1
) -> WorkoutExercise:
    return WorkoutExercise(exercise_id=exercise_id, exercise_order=exercise_order)


def test_success() -> None:
    id = uuid4()
    user_id = uuid4()
    performed_set = make_performed_set()
    exercise_id = 1
    exercise_order = 1
    workout_exercise = make_workout_exercise(
        exercise_id=exercise_id, exercise_order=exercise_order
    )
    performed_exercise = make_performed_exercise(
        exercise_id=exercise_id, exercise_order=exercise_order, sets=[performed_set]
    )

    training_record = TrainingRecord.create_for_workout(
        id=id,
        user_id=user_id,
        workout_reference=DEFAULT_WORKOUT_REFERENCE,
        name=DEFAULT_TITLE_NAME,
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


@pytest.mark.parametrize(
    "workout_exercise, performed_exercise",
    [
        pytest.param(
            [make_workout_exercise(), make_workout_exercise()],
            [make_performed_exercise()],
            id="count missmatch",
        ),
        pytest.param(
            [make_workout_exercise(exercise_id=1, exercise_order=1)],
            [make_performed_exercise(exercise_id=2, exercise_order=1)],
            id="exercise missmatch",
        ),
    ],
)
def test_workout_exercise_missmatch(
    workout_exercise: list[WorkoutExercise], performed_exercise: list[PerformedExercise]
) -> None:
    id = uuid4()
    user_id = uuid4()
    workout_exercise = workout_exercise
    performed_exercise = performed_exercise

    with pytest.raises(WorkoutExerciseMismatchErrorError):
        TrainingRecord.create_for_workout(
            id=id,
            user_id=user_id,
            workout_reference=DEFAULT_WORKOUT_REFERENCE,
            name=DEFAULT_TITLE_NAME,
            period=DEFAULT_TIME_PERIOD,
            workout_exercises=workout_exercise,
            performed_exercises=performed_exercise,
        )
