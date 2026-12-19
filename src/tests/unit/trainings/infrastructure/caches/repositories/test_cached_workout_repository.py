from unittest.mock import AsyncMock
from uuid import uuid4

import pytest

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.domain.models.workout import Workout
from src.trainings.infrastructure.caches.ports import IWorkoutCache
from src.trainings.infrastructure.caches.repositories.workout_repository import (
    CachedWorkoutRepository,
)
from src.trainings.infrastructure.ports import IWorkoutRepository


@pytest.fixture
def mock_repo() -> AsyncMock:
    return AsyncMock(spec=IWorkoutRepository)


@pytest.fixture
def mock_cache() -> AsyncMock:
    return AsyncMock(spec=IWorkoutCache)


@pytest.fixture
def cached_repo(mock_repo: AsyncMock, mock_cache: AsyncMock) -> CachedWorkoutRepository:
    return CachedWorkoutRepository(repo=mock_repo, cache=mock_cache)


DEFAULT_NAME_TEXT = EntityTitle("name")


async def test_save_success(
    mock_repo: AsyncMock, cached_repo: CachedWorkoutRepository, mock_cache: AsyncMock
) -> None:
    workout = Workout(
        id=1,
        user_id=uuid4(),
        name=DEFAULT_NAME_TEXT,
        description=None,
        public=False,
        training_days=[],
    )
    mock_repo.save.return_value = workout

    result = await cached_repo.save(workout=workout)

    assert result == workout
    mock_repo.save.assert_awaited_once_with(workout=workout)
    mock_cache.delete.assert_awaited_once_with(id=workout.id)


async def test_save_not_invalidate_on_error(
    mock_repo: AsyncMock, cached_repo: CachedWorkoutRepository, mock_cache: AsyncMock
) -> None:
    workout = Workout.create(
        user_id=uuid4(), name=DEFAULT_NAME_TEXT, description=None, public=False
    )
    mock_repo.save.side_effect = RuntimeError()

    with pytest.raises(RuntimeError):
        await cached_repo.save(workout=workout)

    mock_repo.save.assert_awaited_once_with(workout=workout)
    mock_cache.delete.assert_not_awaited()


async def test_delete_success(
    mock_repo: AsyncMock, cached_repo: CachedWorkoutRepository, mock_cache: AsyncMock
):
    workout_id = 1

    await cached_repo.delete(id=workout_id)

    mock_repo.delete.assert_awaited_once_with(id=workout_id)
    mock_cache.delete.assert_awaited_once_with(id=workout_id)


async def test_delete_not_invalidate_on_error(
    mock_repo: AsyncMock, cached_repo: CachedWorkoutRepository, mock_cache: AsyncMock
):
    workout_id = 1
    mock_repo.delete.side_effect = RuntimeError

    with pytest.raises(RuntimeError):
        await cached_repo.delete(id=workout_id)

    mock_repo.delete.assert_awaited_once_with(id=workout_id)
    mock_cache.delete.assert_not_awaited()
