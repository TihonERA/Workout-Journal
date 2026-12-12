from unittest.mock import AsyncMock

import pytest

from src.trainings.training_day.application.dto import TrainingDayReadDTO
from src.trainings.training_day.application.ports import (
    ITrainingDayCache,
    ITrainingDayReader,
)
from src.trainings.training_day.infrastructure.caches.readers.cached_training_day_reader import (
    CachedTrainingDayReader,
)


@pytest.fixture
def mock_training_day_reader() -> AsyncMock:
    return AsyncMock(spec=ITrainingDayReader)


@pytest.fixture
def mock_training_day_cache() -> AsyncMock:
    return AsyncMock(spec=ITrainingDayCache)


@pytest.fixture
def cached_training_day_reader(
    mock_training_day_reader: AsyncMock, mock_training_day_cache: AsyncMock
) -> CachedTrainingDayReader:
    return CachedTrainingDayReader(
        reader=mock_training_day_reader, cache=mock_training_day_cache
    )


async def test_cache_hit(
    mock_training_day_reader: AsyncMock,
    cached_training_day_reader: CachedTrainingDayReader,
    mock_training_day_cache: AsyncMock,
) -> None:
    day = TrainingDayReadDTO(
        id=1, workout_id=10, name="day", day_order=1, day_exercises=[]
    )
    mock_training_day_cache.get.return_value = day

    result = await cached_training_day_reader.get(id=day.id)

    assert result == day
    mock_training_day_reader.get.assert_not_awaited()
    mock_training_day_cache.get.assert_awaited_once_with(id=day.id)
    mock_training_day_cache.set.assert_not_awaited()


async def test_cache_miss_reader_returning_day(
    mock_training_day_reader: AsyncMock,
    cached_training_day_reader: CachedTrainingDayReader,
    mock_training_day_cache: AsyncMock,
) -> None:
    day = TrainingDayReadDTO(
        id=1, workout_id=10, name="day", day_order=1, day_exercises=[]
    )
    mock_training_day_reader.get.return_value = day
    mock_training_day_cache.get.return_value = None

    result = await cached_training_day_reader.get(day.id)

    assert result == day
    mock_training_day_reader.get.assert_awaited_once_with(id=day.id)
    mock_training_day_cache.get.assert_awaited_once_with(id=day.id)
    mock_training_day_cache.set.assert_awaited_once_with(training_day=day)


async def test_cache_miss_reader_returning_none(
    mock_training_day_reader: AsyncMock,
    cached_training_day_reader: CachedTrainingDayReader,
    mock_training_day_cache: AsyncMock,
) -> None:
    UNKNOWN_DAY_ID = -1
    mock_training_day_reader.get.return_value = None
    mock_training_day_cache.get.return_value = None

    result = await cached_training_day_reader.get(id=UNKNOWN_DAY_ID)

    assert result is None
    mock_training_day_reader.get.assert_awaited_once_with(id=UNKNOWN_DAY_ID)
    mock_training_day_cache.get.assert_awaited_once_with(id=UNKNOWN_DAY_ID)
    mock_training_day_cache.set.assert_not_awaited()
