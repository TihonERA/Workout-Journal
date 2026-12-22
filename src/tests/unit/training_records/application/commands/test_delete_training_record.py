from uuid import UUID

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.training_records.constants import DEFAULT_USER_ID
from src.tests.unit.training_records.fakes.fake_training_record_repository import (
    FakeTrainingRecordRepository,
)
from src.tests.unit.training_records.persisting_factories.persistent_training_record_factory import (
    PersistentTrainingRecordFactory,
)
from src.training_records.application.commands.delete_training_record import (
    DeleteTrainingRecord,
)
from src.training_records.application.exceptions import TrainingRecordNotFoundError
from src.training_records.domain.exceptions.training_record import (
    TrainingRecordAccessDeniedError,
)


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> DeleteTrainingRecord:
    return DeleteTrainingRecord(unit_of_work=fake_uow)


async def test_success(
    pers_tr_record_factory: PersistentTrainingRecordFactory,
    use_case: DeleteTrainingRecord,
    tr_record_repo: FakeTrainingRecordRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    training_record = await pers_tr_record_factory.create_standalone()

    await use_case(user_id=training_record.user_id, id=training_record.id)

    training_record = await tr_record_repo.get_by_id(id=training_record.id)
    assert training_record is None
    assert fake_uow.committed


async def test_not_found(use_case: DeleteTrainingRecord) -> None:
    unknown_day_id = UUID("00000000-0000-0000-0000-000000000010")
    with pytest.raises(TrainingRecordNotFoundError):
        await use_case(user_id=DEFAULT_USER_ID, id=unknown_day_id)


async def test_access_denied(
    pers_tr_record_factory: PersistentTrainingRecordFactory,
    use_case: DeleteTrainingRecord,
    tr_record_repo: FakeTrainingRecordRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    training_record = await pers_tr_record_factory.create_standalone()
    unknown_user_id = UUID("00000000-0000-0000-0000-000000000010")

    with pytest.raises(TrainingRecordAccessDeniedError):
        await use_case(user_id=unknown_user_id, id=training_record.id)

    training_record = await tr_record_repo.get_by_id(id=training_record.id)
    assert training_record is not None
    assert not fake_uow.committed
