import pytest

from src.tests.unit.constants import (
    DEFAULT_NAME_TEXT,
    DEFAULT_TITLE,
    DEFAULT_USER_ID,
)
from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.training_records.constants import (
    DEFAULT_FINISHED_AT,
    DEFAULT_ID,
    DEFAULT_STARTED_AT,
    DEFAULT_TIME_PERIOD,
)
from src.tests.unit.training_records.factories import (
    make_performed_exercise,
    make_performed_exercise_input,
    make_performed_set,
    make_performed_set_input,
)
from src.tests.unit.training_records.fakes.fake_training_record_repository import (
    FakeTrainingRecordRepository,
)
from src.training_records.application.commands.create_standalone_training_record import (
    CreateStandaloneTrainingRecord,
)
from src.training_records.application.dto import (
    CreateStandaloneTrainingRecordCommand,
)
from src.training_records.domain.models.training_record import TrainingRecord


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> CreateStandaloneTrainingRecord:
    return CreateStandaloneTrainingRecord(unit_of_work=fake_uow)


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
