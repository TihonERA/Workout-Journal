import pytest

from src.tests.unit.trainings.factories.training_day_factories import (
    TrainingDayDTOFactory,
)
from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.workout.decorators.factories.workout_cache_factories import (
    WorkoutCacheFactory,
)
from src.trainings.application.decorators.caches.training_day.create_training_day import (
    CachedCreateTrainingDay,
)
from src.trainings.application.ports.training_day import (
    ICreateTrainingDayUseCase,
)
from src.trainings.application.ports.workout import IWorkoutCache


@pytest.fixture
def cached_use_case(
    create_training_day_use_case: ICreateTrainingDayUseCase,
    workout_cache: IWorkoutCache,
) -> CachedCreateTrainingDay:
    return CachedCreateTrainingDay(create_training_day_use_case, workout_cache)


async def test_success(
    workout_factory: WorkoutFactory,
    workout_cache_factory: WorkoutCacheFactory,
    tr_day_dto_factory: TrainingDayDTOFactory,
    cached_use_case: ICreateTrainingDayUseCase,
    workout_cache: IWorkoutCache,
) -> None:
    workout = await workout_factory.create_workout()
    assert workout.id is not None

    await workout_cache_factory.seed_workout(workout)

    workout_from_cache = await workout_cache.get(workout.id)
    assert workout_from_cache is not None

    command = tr_day_dto_factory.make_create_tr_day_command(
        user_id=workout.user_id, workout_id=workout.id
    )

    training_day = await cached_use_case(command)
    assert training_day.id is not None

    workout_from_cache = await workout_cache.get(workout.id)
    assert workout_from_cache is None
