import pytest

from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fakes.fake_workout_repository import FakeWorkoutRepository


@pytest.fixture
def workout_factory(workout_repo: FakeWorkoutRepository) -> WorkoutFactory:
    return WorkoutFactory(workout_repo)
