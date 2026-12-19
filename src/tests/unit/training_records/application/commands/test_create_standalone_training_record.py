
import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.training_records.constants import (
    DEFAULT_EXERCISE_ID,
    DEFAULT_EXERCISE_ORDER,
    DEFAULT_FINISHED_AT,
    DEFAULT_ID,
    DEFAULT_NAME_TEXT,
    DEFAULT_REPS,
    DEFAULT_SET_NUMBER,
    DEFAULT_STARTED_AT,
    DEFAULT_TIME_FOR_SET_IN_SECONDS,
    DEFAULT_TIME_PERIOD,
    DEFAULT_TITLE,
    DEFAULT_USER_ID,
    DEFAULT_WEIGHT,
)
from src.tests.unit.training_records.factories import (
    make_performed_exercise,
    make_performed_set,
)
from src.tests.unit.training_records.fakes.fake_training_record_repository import (
    FakeTrainingRecordRepository,
)
from src.training_records.application.commands.create_standalone_training_record import (
    CreateStandaloneTrainingRecord,
)
from src.training_records.application.dto import (
    CreateStandaloneTrainingRecordCommand,
    PerformedExerciseInput,
    PerformedSetInput,
)
from src.training_records.domain.models.training_record import TrainingRecord


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> CreateStandaloneTrainingRecord:
    return CreateStandaloneTrainingRecord(unit_of_work=fake_uow)


def make_performed_set_input(
    set_number: int = DEFAULT_SET_NUMBER,
    reps: int = DEFAULT_REPS,
    weight: float = DEFAULT_WEIGHT,
    time_for_set_in_seconds: int = DEFAULT_TIME_FOR_SET_IN_SECONDS,
) -> PerformedSetInput:
    return PerformedSetInput(
        set_number=set_number,
        reps=reps,
        weight=weight,
        time_for_set_in_seconds=time_for_set_in_seconds,
    )


def make_performed_exercise_input(
    exercise_id: int = DEFAULT_EXERCISE_ID,
    exercise_order: int = DEFAULT_EXERCISE_ORDER,
    sets: list[PerformedSetInput] | None = None,
) -> PerformedExerciseInput:
    return PerformedExerciseInput(
        exercise_id=exercise_id, exercise_order=exercise_order, sets=sets or []
    )


async def test_success(
    use_case: CreateStandaloneTrainingRecord,
    tr_record_repo: FakeTrainingRecordRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    command = CreateStandaloneTrainingRecordCommand(
        id=DEFAULT_ID,
        user_id=DEFAULT_USER_ID,
        name=DEFAULT_NAME_TEXT,
        started_at=DEFAULT_STARTED_AT,
        finished_at=DEFAULT_FINISHED_AT,
        performed_exercises=[
            make_performed_exercise_input(sets=[make_performed_set_input()])
        ],
    )
    expected = TrainingRecord.create_standalone(
        id=DEFAULT_ID,
        user_id=DEFAULT_USER_ID,
        name=DEFAULT_TITLE,
        period=DEFAULT_TIME_PERIOD,
        performed_exercises=[make_performed_exercise(sets=[make_performed_set()])],
    )

    await use_case(command=command)

    training_record = await tr_record_repo.get_by_id(id=DEFAULT_ID)
    assert training_record == expected
    assert fake_uow.committed
