import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.fakes.fake_workout_repository import FakeWorkoutRepository


@pytest.fixture
def storage() -> dict:
    return {}


@pytest.fixture
def workout_repo(storage) -> FakeWorkoutRepository:
    return FakeWorkoutRepository(storage)


@pytest.fixture
def fake_uow(
    workout_repo: FakeWorkoutRepository,
) -> FakeUnitOfWork:
    return FakeUnitOfWork(workout_repo=workout_repo)
