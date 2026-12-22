import pytest

from src.tests.unit.training_records.fakes.fake_training_record_repository import (
    FakeTrainingRecordRepository,
)
from src.tests.unit.training_records.persisting_factories.persistent_training_record_factory import (
    PersistentTrainingRecordFactory,
)


@pytest.fixture
def pers_tr_record_factory(
    tr_record_repo: FakeTrainingRecordRepository,
) -> PersistentTrainingRecordFactory:
    return PersistentTrainingRecordFactory(tr_record_repo=tr_record_repo)
