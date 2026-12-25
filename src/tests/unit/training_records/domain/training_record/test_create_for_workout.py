import pytest

from src.tests.unit.constants import DEFAULT_TITLE
from src.tests.unit.training_records.constants import (
    DEFAULT_ID,
    DEFAULT_REPS,
    DEFAULT_SET_NUMBER,
    DEFAULT_TIME_FOR_SET_IN_SECONDS,
    DEFAULT_TIME_PERIOD,
    DEFAULT_USER_ID,
    DEFAULT_WEIGHT,
)
from src.tests.unit.training_records.factories import (
    make_performed_exercise,
    make_performed_set,
)
from src.training_records.domain.exceptions.exercise_record import (
    SetNumberUniquenessError,
)
from src.training_records.domain.exceptions.training_record import (
    InvalidPerformedExercisesOrderError,
    WorkoutExerciseMismatchErrorError,
)
from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.domain.value_objects.performed_exercise import (
    PerformedExercise,
)
from src.training_records.domain.value_objects.workout_exercise import WorkoutExercise
from src.training_records.domain.value_objects.workout_reference import WorkoutReference

DEFAULT_WORKOUT_REFERENCE = WorkoutReference(workout_id=1, day_id=1)
DEFAULT_WORKOUT_EXERCISE_ID = 1
DEFAULT_WORKOUT_EXERCISE_ORDER = 1


def make_workout_exercise(
    exercise_id: int = DEFAULT_WORKOUT_EXERCISE_ID,
    exercise_order: int = DEFAULT_WORKOUT_EXERCISE_ORDER,
) -> WorkoutExercise:
    return WorkoutExercise(exercise_id=exercise_id, exercise_order=exercise_order)


def test_success() -> None:
    training_record = TrainingRecord.create_for_workout(
        id=DEFAULT_ID,
        user_id=DEFAULT_USER_ID,
        workout_reference=DEFAULT_WORKOUT_REFERENCE,
        name=DEFAULT_TITLE,
        period=DEFAULT_TIME_PERIOD,
        workout_exercises=[make_workout_exercise()],
        performed_exercises=[make_performed_exercise(sets=[make_performed_set()])],
    )

    assert training_record.id == DEFAULT_ID
    assert training_record.user_id == DEFAULT_USER_ID
    assert training_record.workout_reference == DEFAULT_WORKOUT_REFERENCE
    assert training_record.name == DEFAULT_TITLE
    assert training_record.period == DEFAULT_TIME_PERIOD
    assert len(training_record.exercise_records) == 1
    exercise_record = training_record.exercise_records[0]
    assert exercise_record.exercise_id == DEFAULT_WORKOUT_EXERCISE_ID
    assert exercise_record.exercise_order.value == DEFAULT_WORKOUT_EXERCISE_ORDER
    assert len(exercise_record.sets) == 1
    set_record = exercise_record.sets[0]
    assert set_record.set_number.value == DEFAULT_SET_NUMBER
    assert set_record.reps is not None
    assert set_record.reps.value == DEFAULT_REPS
    assert set_record.weight is not None
    assert set_record.weight.value == DEFAULT_WEIGHT
    assert set_record.time_for_set_in_seconds is not None
    assert set_record.time_for_set_in_seconds.value == DEFAULT_TIME_FOR_SET_IN_SECONDS


@pytest.mark.parametrize(
    "workout_exercise, performed_exercise",
    [
        pytest.param(
            [make_workout_exercise(), make_workout_exercise()],
            [make_performed_exercise()],
            id="count missmatch",
        ),
        pytest.param(
            [make_workout_exercise()],
            [make_performed_exercise(exercise_id=2)],
            id="exercise missmatch",
        ),
    ],
)
def test_workout_exercise_missmatch(
    workout_exercise: list[WorkoutExercise], performed_exercise: list[PerformedExercise]
) -> None:
    workout_exercise = workout_exercise
    performed_exercise = performed_exercise

    with pytest.raises(WorkoutExerciseMismatchErrorError):
        TrainingRecord.create_for_workout(
            id=DEFAULT_ID,
            user_id=DEFAULT_USER_ID,
            workout_reference=DEFAULT_WORKOUT_REFERENCE,
            name=DEFAULT_TITLE,
            period=DEFAULT_TIME_PERIOD,
            workout_exercises=workout_exercise,
            performed_exercises=performed_exercise,
        )


def test_duplicate_set_number() -> None:
    with pytest.raises(SetNumberUniquenessError):
        TrainingRecord.create_for_workout(
            id=DEFAULT_ID,
            user_id=DEFAULT_USER_ID,
            workout_reference=DEFAULT_WORKOUT_REFERENCE,
            name=DEFAULT_TITLE,
            period=DEFAULT_TIME_PERIOD,
            workout_exercises=[make_workout_exercise()],
            performed_exercises=[
                make_performed_exercise(
                    sets=[
                        make_performed_set(set_number=1),
                        make_performed_set(set_number=1),
                    ]
                )
            ],
        )


def test_not_sequential_performed_exercise_order() -> None:
    with pytest.raises(InvalidPerformedExercisesOrderError):
        TrainingRecord.create_for_workout(
            id=DEFAULT_ID,
            user_id=DEFAULT_USER_ID,
            workout_reference=DEFAULT_WORKOUT_REFERENCE,
            name=DEFAULT_TITLE,
            period=DEFAULT_TIME_PERIOD,
            workout_exercises=[make_workout_exercise()],
            performed_exercises=[
                make_performed_exercise(exercise_order=1),
                make_performed_exercise(exercise_order=3),
            ],
        )
