from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from src.trainings.application.dto.workout import WorkoutReadDTO
from src.trainings.application.ports.workout import IWorkoutReader
from src.trainings.infrastructure.caches.ports import IWorkoutCache
from src.trainings.infrastructure.caches.readers.cached_workout_reader import (
    CachedWorkoutReader,
)


@pytest.fixture
def mock_workout_reader() -> AsyncMock:
    return AsyncMock(spec=IWorkoutReader)


@pytest.fixture
def mock_workout_cache() -> AsyncMock:
    return AsyncMock(spec=IWorkoutCache)


@pytest.fixture
def cached_workout_reader(
    mock_workout_reader: AsyncMock, mock_workout_cache: AsyncMock
) -> CachedWorkoutReader:
    return CachedWorkoutReader(reader=mock_workout_reader, cache=mock_workout_cache)


async def test_cache_hit(
    mock_workout_reader: AsyncMock,
    cached_workout_reader: CachedWorkoutReader,
    mock_workout_cache: AsyncMock,
) -> None:
    workout = WorkoutReadDTO(
        id=1,
        user_id=uuid4(),
        name="workout",
        description=None,
        public=True,
        training_days=[],
    )
    mock_workout_cache.get.return_value = workout

    result = await cached_workout_reader.get(user_id=workout.user_id, id=workout.id)

    assert result == workout
    mock_workout_reader.get.assert_not_awaited()
    mock_workout_cache.get.assert_awaited_once_with(id=workout.id)
    mock_workout_cache.set.assert_not_awaited()


async def test_cache_miss_reader_returning_workout(
    mock_workout_reader: AsyncMock,
    cached_workout_reader: CachedWorkoutReader,
    mock_workout_cache: AsyncMock,
) -> None:
    workout = WorkoutReadDTO(
        id=1,
        user_id=uuid4(),
        name="workout",
        description=None,
        public=True,
        training_days=[],
    )
    mock_workout_reader.get.return_value = workout
    mock_workout_cache.get.return_value = None

    result = await cached_workout_reader.get(user_id=workout.user_id, id=workout.id)

    assert result == workout
    mock_workout_reader.get.assert_awaited_once_with(
        user_id=workout.user_id, id=workout.id
    )
    mock_workout_cache.get.assert_awaited_once_with(id=workout.id)
    mock_workout_cache.set.assert_awaited_once_with(workout=workout)


async def test_cache_miss_reader_returning_none(
    mock_workout_reader: AsyncMock,
    cached_workout_reader: CachedWorkoutReader,
    mock_workout_cache: AsyncMock,
) -> None:
    UNKNOWN_WORKOUT_ID = -1
    UNKNOWN_USER_ID = uuid4()
    mock_workout_reader.get.return_value = None
    mock_workout_cache.get.return_value = None

    result = await cached_workout_reader.get(
        user_id=UNKNOWN_USER_ID, id=UNKNOWN_WORKOUT_ID
    )

    assert result is None
    mock_workout_reader.get.assert_awaited_once_with(
        user_id=UNKNOWN_USER_ID, id=UNKNOWN_WORKOUT_ID
    )
    mock_workout_cache.get.assert_awaited_once_with(id=UNKNOWN_WORKOUT_ID)
    mock_workout_cache.set.assert_not_awaited()
