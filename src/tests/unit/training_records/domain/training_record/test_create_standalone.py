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
from src.tests.unit.training_records.domain.training_record.test_create_for_workout import (
    DEFAULT_WORKOUT_EXERCISE_ID,
    DEFAULT_WORKOUT_EXERCISE_ORDER,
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
    TrainingRecordEmptyError,
)
from src.training_records.domain.models.training_record import TrainingRecord


def test_success() -> None:
    performed_set = make_performed_set()
    performed_exercise = make_performed_exercise(sets=[performed_set])

    training_record = TrainingRecord.create_standalone(
        id=DEFAULT_ID,
        user_id=DEFAULT_USER_ID,
        name=DEFAULT_TITLE,
        period=DEFAULT_TIME_PERIOD,
        performed_exercises=[performed_exercise],
    )

    assert training_record.id == DEFAULT_ID
    assert training_record.user_id == DEFAULT_USER_ID
    assert training_record.workout_reference is None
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


def test_empty_performed_exercise() -> None:
    with pytest.raises(TrainingRecordEmptyError):
        TrainingRecord.create_standalone(
            id=DEFAULT_ID,
            user_id=DEFAULT_USER_ID,
            name=DEFAULT_TITLE,
            period=DEFAULT_TIME_PERIOD,
            performed_exercises=[],
        )


def test_duplicate_set_number() -> None:
    with pytest.raises(SetNumberUniquenessError):
        TrainingRecord.create_standalone(
            id=DEFAULT_ID,
            user_id=DEFAULT_USER_ID,
            name=DEFAULT_TITLE,
            period=DEFAULT_TIME_PERIOD,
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
        TrainingRecord.create_standalone(
            id=DEFAULT_ID,
            user_id=DEFAULT_USER_ID,
            name=DEFAULT_TITLE,
            period=DEFAULT_TIME_PERIOD,
            performed_exercises=[
                make_performed_exercise(exercise_order=1),
                make_performed_exercise(exercise_order=3),
            ],
        )
