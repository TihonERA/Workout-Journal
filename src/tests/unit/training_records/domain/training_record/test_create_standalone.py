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
    TrainingRecordEmptyError,
)
from src.training_records.domain.models.training_record import TrainingRecord


def test_success() -> None:
    id = uuid4()
    user_id = uuid4()
    performed_set = make_performed_set()
    performed_exercise = make_performed_exercise(sets=[performed_set])

    record = TrainingRecord.create_standalone(
        id=id,
        user_id=user_id,
        name=DEFAULT_TITLE_NAME,
        period=DEFAULT_TIME_PERIOD,
        performed_exercises=[performed_exercise],
    )

    assert record.id == id
    assert record.user_id == user_id
    assert record.name == DEFAULT_NAME
    assert record.period == DEFAULT_TIME_PERIOD
    assert len(record.exercise_records) == 1
    exercise_record = record.exercise_records[0]
    assert exercise_record.exercise_id == performed_exercise.exercise_id
    assert exercise_record.exercise_order == performed_exercise.exercise_order
    assert len(exercise_record.sets) == 1
    set_record = exercise_record.sets[0]
    assert set_record.set_number == performed_set.set_number
    assert set_record.reps == performed_set.reps
    assert set_record.weight == performed_set.weight
    assert set_record.time_for_set_in_seconds == performed_set.time_for_set_in_seconds


def test_empty_performed_exercise() -> None:
    id = uuid4()
    user_id = uuid4()

    with pytest.raises(TrainingRecordEmptyError):
        TrainingRecord.create_standalone(
            id=id,
            user_id=user_id,
            name=DEFAULT_TITLE_NAME,
            period=DEFAULT_TIME_PERIOD,
            performed_exercises=[],
        )
