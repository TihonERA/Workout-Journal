from unittest.mock import AsyncMock

import pytest

from src.trainings.application.decorators.caches.training_day.get_training_day import (
    CachedGetTrainingDayUseCase,
)
from src.trainings.application.dto.training_day import TrainingDayReadDTO
from src.trainings.application.ports.training_day import (
    ITrainingDayCache,
    ITrainingDayReader,
)


@pytest.fixture
def mock_use_case() -> AsyncMock:
    return AsyncMock(spec=ITrainingDayReader)


@pytest.fixture
def mock_training_day_cache() -> AsyncMock:
    return AsyncMock(spec=ITrainingDayCache)


@pytest.fixture
def cached_use_case(
    mock_use_case: AsyncMock, mock_training_day_cache: AsyncMock
) -> CachedGetTrainingDayUseCase:
    return CachedGetTrainingDayUseCase(mock_use_case, mock_training_day_cache)


async def test_cache_miss(
    cached_use_case: CachedGetTrainingDayUseCase,
    mock_use_case: AsyncMock,
    mock_training_day_cache: AsyncMock,
) -> None:
    expected_training_day = TrainingDayReadDTO(
        id=1, workout_id=10, name="Legs", day_order=1, day_exercises=[]
    )

    mock_training_day_cache.get.return_value = None
    mock_use_case.return_value = expected_training_day

    result = await cached_use_case(day_id=expected_training_day.id)
    assert result == expected_training_day

    mock_training_day_cache.get.assert_awaited_once_with(id=expected_training_day.id)
    mock_use_case.assert_awaited_once_with(day_id=expected_training_day.id)
    mock_training_day_cache.set.assert_awaited_once_with(
        training_day=expected_training_day
    )


async def test_cache_hit(
    cached_use_case: CachedGetTrainingDayUseCase,
    mock_use_case: AsyncMock,
    mock_training_day_cache: AsyncMock,
) -> None:
    expected_training_day = TrainingDayReadDTO(
        id=1, workout_id=10, name="Legs", day_order=1, day_exercises=[]
    )

    mock_training_day_cache.get.return_value = expected_training_day

    result = await cached_use_case(day_id=expected_training_day.id)
    assert result == expected_training_day

    mock_training_day_cache.get.assert_awaited_once_with(id=expected_training_day.id)
    mock_use_case.assert_not_awaited()
    mock_training_day_cache.set.assert_not_awaited()


async def test_propagates_error_without_caching(
    cached_use_case: CachedGetTrainingDayUseCase,
    mock_use_case: AsyncMock,
    mock_training_day_cache: AsyncMock,
) -> None:
    day_id = 1

    mock_training_day_cache.get.return_value = None
    mock_use_case.side_effect = RuntimeError("Something went wrong")

    with pytest.raises(RuntimeError):
        await cached_use_case(day_id=day_id)

    mock_training_day_cache.get.assert_awaited_once_with(id=day_id)
    mock_use_case.assert_awaited_once_with(day_id=day_id)
    mock_training_day_cache.set.assert_not_awaited()
