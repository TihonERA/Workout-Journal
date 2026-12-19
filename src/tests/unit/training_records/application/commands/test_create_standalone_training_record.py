from datetime import datetime, timedelta, timezone
from uuid import uuid4

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.training_records.constants import (
    DEFAULT_FINISHED_AT,
    DEFAULT_ID,
    DEFAULT_NAME,
    DEFAULT_STARTED_AT,
    DEFAULT_USER_ID,
)
from src.tests.unit.training_records.factories import (
    make_performed_exercise,
)
from src.training_records.application.commands.create_standalone_training_record import (
    CreateStandaloneTrainingRecord,
)
from src.training_records.application.dto import (
    CreateStandaloneTrainingRecordCommand,
    PerformedExerciseInput,
    PerformedSetInput,
)


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> CreateStandaloneTrainingRecord:
    return CreateStandaloneTrainingRecord(unit_of_work=fake_uow)


def make_performed_set_input(
    set_number: int = 1,
    reps: int = 1,
    weight: int = 1,
    time_for_set_in_seconds: int = 70,
) -> PerformedSetInput:
    return PerformedSetInput(
        set_number=set_number,
        reps=reps,
        weight=weight,
        time_for_set_in_seconds=time_for_set_in_seconds,
    )


def make_performed_exercise_input(
    exercise_id: int = 1,
    exercise_order: int = 1,
    sets: list[PerformedSetInput] | None = None,
) -> PerformedExerciseInput:
    return PerformedExerciseInput(
        exercise_id=exercise_id, exercise_order=exercise_order, sets=sets or []
    )


def test_success() -> None:
    command = CreateStandaloneTrainingRecordCommand(
        id=DEFAULT_ID,
        user_id=DEFAULT_USER_ID,
        name=DEFAULT_NAME,
        started_at=DEFAULT_STARTED_AT,
        finished_at=DEFAULT_FINISHED_AT,
        performed_exercises=[
            make_performed_exercise_input(sets=[make_performed_set_input()])
        ],
    )
    expected = make_performed_exercise()
