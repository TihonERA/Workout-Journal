import pytest

from src.tests.unit.trainings.workout.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.workout.fake_objects.fake_workout_cache import (
    FakeWorkoutCache,
)
from src.tests.unit.trainings.workout.helpers import assert_same_workouts
from src.trainings.workout.application.decorators.caches.get_workout import (
    CachedGetWorkoutUseCase,
)
from src.trainings.workout.application.use_cases.get_workout import GetWorkoutUseCase


@pytest.fixture
def cached_use_case(
    get_workout_use_case: GetWorkoutUseCase, workout_cache: FakeWorkoutCache
) -> CachedGetWorkoutUseCase:
    return CachedGetWorkoutUseCase(get_workout_use_case, workout_cache)


async def test_success(
    workout_factory: WorkoutFactory,
    cached_use_case: CachedGetWorkoutUseCase,
    workout_cache: FakeWorkoutCache,
) -> None:
    workout = await workout_factory.create_workout()
    assert workout.id is not None

    await cached_use_case(workout.user_id, workout.id)

    workout_from_cache = await workout_cache.get(workout.id)

    assert workout_from_cache is not None
    assert_same_workouts(workout, workout_from_cache)
