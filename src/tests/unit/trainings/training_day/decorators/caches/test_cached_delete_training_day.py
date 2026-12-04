from unittest.mock import AsyncMock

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
def mock_use_case() -> AsyncMock:
    return AsyncMock(spec=IDeleteTrainingDayUseCase)


@pytest.fixture
def mock_workout_cache() -> AsyncMock:
    return AsyncMock(spec=IWorkoutCache)


@pytest.fixture
def mock_training_day_cache() -> AsyncMock:
    return AsyncMock(spec=ITrainingDayCache)


@pytest.fixture
def cached_use_case(
    mock_use_case: AsyncMock,
    mock_workout_cache: AsyncMock,
    mock_training_day_cache: AsyncMock,
) -> CachedDeleteTrainingDay:
    return CachedDeleteTrainingDay(
        mock_use_case, mock_workout_cache, mock_training_day_cache
    )


async def test_success(
    cached_use_case: CachedDeleteTrainingDay,
    mock_use_case: AsyncMock,
    mock_workout_cache: AsyncMock,
    mock_training_day_cache: AsyncMock,
) -> None:
    workout_id = 1
    day_id = 10

    result = await cached_use_case(workout_id=workout_id, day_id=day_id)

    assert result is None
    mock_use_case.assert_awaited_once_with(workout_id=workout_id, day_id=day_id)
    mock_workout_cache.delete.assert_awaited_once_with(id=workout_id)
    mock_training_day_cache.delete.assert_awaited_once_with(id=day_id)


async def test_does_invalidate_cache_on_error(
    cached_use_case: CachedDeleteTrainingDay,
    mock_use_case: AsyncMock,
    mock_workout_cache: AsyncMock,
    mock_training_day_cache: AsyncMock,
) -> None:
    workout_id = 1
    day_id = 10

    mock_use_case.side_effect = RuntimeError("Something went wrong")

    with pytest.raises(RuntimeError, match="Something went wrong"):
        await cached_use_case(workout_id=workout_id, day_id=day_id)

    mock_use_case.assert_awaited_once_with(workout_id=workout_id, day_id=day_id)
    mock_workout_cache.delete.assert_not_awaited()
    mock_training_day_cache.delete.assert_not_awaited()
