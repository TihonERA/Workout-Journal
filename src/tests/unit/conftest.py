import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.training_records.fakes.fake_training_record_repository import (
    FakeTrainingRecordRepository,
)
from src.tests.unit.trainings.fakes.fake_workout_repository import FakeWorkoutRepository
from src.tests.unit.user.fakes.fake_user_repo import FakeUserRepo


@pytest.fixture
def storage() -> dict:
    return {}


@pytest.fixture
def workout_repo(storage) -> FakeWorkoutRepository:
    return FakeWorkoutRepository(storage)


@pytest.fixture
def tr_record_repo() -> FakeTrainingRecordRepository:
    return FakeTrainingRecordRepository()


@pytest.fixture
def user_repo() -> FakeUserRepo:
    return FakeUserRepo()


@pytest.fixture
def fake_uow(
    workout_repo: FakeWorkoutRepository,
    tr_record_repo: FakeTrainingRecordRepository,
    user_repo: FakeUserRepo,
) -> FakeUnitOfWork:
    return FakeUnitOfWork(
        workout_repo=workout_repo,
        training_record_repo=tr_record_repo,
        user_repo=user_repo,
    )
