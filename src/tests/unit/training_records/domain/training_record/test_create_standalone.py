from datetime import datetime, timedelta, timezone
from uuid import uuid4

import pytest

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.training_records.domain.exceptions.training_record import (
    TrainingRecordEmptyError,
)
from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.domain.value_objects.performed_exercise import (
    PerformedExercise,
)
from src.training_records.domain.value_objects.performed_sets import PerformedSet
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.time_stamp import TimeStamp

DEFAULT_NAME = EntityTitle(value="record")
DEFAULT_START = datetime(
    year=2026, month=12, day=19, hour=13, minute=51, tzinfo=timezone.utc
)
VALID_TIME_PERIOD = TimePeriod(
    started_at=TimeStamp(DEFAULT_START),
    finished_at=TimeStamp(DEFAULT_START + timedelta(minutes=10)),
)


def make_performed_set(
    set_number=1, reps=10, weight=30, time_for_set_in_seconds=70
) -> PerformedSet:
    return PerformedSet(
        set_number=set_number,
        reps=reps,
        weight=weight,
        time_for_set_in_seconds=time_for_set_in_seconds,
    )


def make_performed_exercise(
    exercise_id=1, exercise_order=1, sets: list[PerformedSet] | None = None
) -> PerformedExercise:
    return PerformedExercise(
        exercise_id=exercise_id, exercise_order=exercise_order, sets=sets or []
    )


def test_success() -> None:
    id = uuid4()
    user_id = uuid4()
    performed_set = make_performed_set()
    performed_exercise = make_performed_exercise(sets=[performed_set])

    record = TrainingRecord.create_standalone(
        id=id,
        user_id=user_id,
        name=DEFAULT_NAME,
        period=VALID_TIME_PERIOD,
        performed_exercises=[performed_exercise],
    )

    assert record.id == id
    assert record.user_id == user_id
    assert record.name == DEFAULT_NAME
    assert record.period == VALID_TIME_PERIOD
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
            name=DEFAULT_NAME,
            period=VALID_TIME_PERIOD,
            performed_exercises=[],
        )
