import pytest

from src.tests.unit.trainings.factories.training_day_factories import TrainingDayFactory
from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.training_day.decorators.factories.training_day_cache_factory import (
    TrainingDayCacheFactory,
)
from src.tests.unit.trainings.workout.decorators.factories.workout_cache_factories import (
    WorkoutCacheFactory,
)
from src.trainings.application.decorators.caches.training_day.delete_training_day import (
    CachedDeleteTrainingDay,
)
from src.trainings.application.ports.training_day import (
    IDeleteTrainingDayUseCase,
    ITrainingDayCache,
)
from src.trainings.application.ports.workout import IWorkoutCache


@pytest.fixture
def cached_use_case(
    delete_training_day_use_case: IDeleteTrainingDayUseCase,
    workout_cache: IWorkoutCache,
    training_day_cache: ITrainingDayCache,
) -> CachedDeleteTrainingDay:
    return CachedDeleteTrainingDay(
        delete_training_day_use_case, workout_cache, training_day_cache
    )


async def test_success(
    workout_factory: WorkoutFactory,
    workout_cache_factory: WorkoutCacheFactory,
    tr_day_factory: TrainingDayFactory,
    tr_day_cache_factory: TrainingDayCacheFactory,
    cached_use_case: IDeleteTrainingDayUseCase,
    workout_cache: IWorkoutCache,
    training_day_cache: ITrainingDayCache,
) -> None:
    workout = await workout_factory.create_workout()
    assert workout.id is not None

    await workout_cache_factory.seed_workout(workout)
    assert (await workout_cache.get(workout.id)) is not None

    training_day = await tr_day_factory.create_tr_day(workout.id)
    assert training_day.id is not None

    await tr_day_cache_factory.seed_training_day(training_day)
    assert (await training_day_cache.get(training_day.id)) is not None

    await cached_use_case(workout_id=workout.id, day_id=training_day.id)

    assert (await workout_cache.get(workout.id)) is None
    assert (await training_day_cache.get(training_day.id)) is None
