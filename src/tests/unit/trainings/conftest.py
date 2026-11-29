import pytest
from faker import Faker

from src.tests.unit.fake_objects.fake_workout_repository import FakeWorkoutRepository
from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fake_objects.fake_workout_reader import (
    FakeWorkoutReader,
)
from src.tests.unit.trainings.workout.decorators.factories.workout_cache_factories import (
    WorkoutCacheFactory,
)
from src.tests.unit.trainings.workout.decorators.fake_objects.fake_workout_cache import (
    FakeWorkoutCache,
)


@pytest.fixture
def workout_reader(storage) -> FakeWorkoutReader:
    return FakeWorkoutReader(storage)


@pytest.fixture
def workout_factory(
    workout_repo: FakeWorkoutRepository, faker: Faker
) -> WorkoutFactory:
    return WorkoutFactory(workout_repo, faker)


@pytest.fixture
def workout_cache() -> FakeWorkoutCache:
    return FakeWorkoutCache()


@pytest.fixture
def workout_cache_factory(workout_cache: FakeWorkoutCache) -> WorkoutCacheFactory:
    return WorkoutCacheFactory(workout_cache)
