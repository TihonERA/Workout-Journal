from unittest.mock import AsyncMock

import pytest

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.training_day.application.decorators.caches.update_training_day import (
    CachedUpdateTrainingDayUseCase,
)
from src.trainings.training_day.application.dto import UpdateTrainingDayCommand
from src.trainings.training_day.application.ports import (
    ITrainingDayCache,
    IUpdateTrainingDayUseCase,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay
from src.trainings.training_day.domain.value_objects.day_order import DayOrder
from src.trainings.workout.application.ports import IWorkoutCache


@pytest.fixture
def mock_use_case() -> AsyncMock:
    return AsyncMock(spec=IUpdateTrainingDayUseCase)


@pytest.fixture
def mock_training_day_cache() -> AsyncMock:
    return AsyncMock(spec=ITrainingDayCache)


@pytest.fixture
def mock_workout_cache() -> AsyncMock:
    return AsyncMock(spec=IWorkoutCache)


@pytest.fixture
def cached_use_case(
    mock_use_case: AsyncMock,
    mock_training_day_cache: AsyncMock,
    mock_workout_cache: AsyncMock,
) -> CachedUpdateTrainingDayUseCase:
    return CachedUpdateTrainingDayUseCase(
        use_case=mock_use_case,
        workout_cache=mock_workout_cache,
        training_day_cache=mock_training_day_cache,
    )


async def test_success(
    cached_use_case: CachedUpdateTrainingDayUseCase,
    mock_use_case: AsyncMock,
    mock_training_day_cache: AsyncMock,
    mock_workout_cache: AsyncMock,
) -> None:
    day_id = 1
    workout_id = 10
    name = "name"
    day_order = 1

    command = UpdateTrainingDayCommand(
        day_id=day_id, workout_id=workout_id, name=name, day_order=day_order
    )

    expected_training_day = TrainingDay(
        id=day_id,
        workout_id=workout_id,
        name=EntityTitle(name),
        day_order=DayOrder(day_order),
        day_exercises=[],
    )

    mock_use_case.return_value = expected_training_day

    result = await cached_use_case(command)

    assert result == expected_training_day
    mock_use_case.assert_awaited_once_with(command=command)
    mock_training_day_cache.delete.assert_awaited_once_with(id=day_id)
    mock_workout_cache.delete.assert_awaited_once_with(id=workout_id)


async def test_does_not_invalidate_cache_on_error(
    cached_use_case: CachedUpdateTrainingDayUseCase,
    mock_use_case: AsyncMock,
    mock_training_day_cache: AsyncMock,
    mock_workout_cache: AsyncMock,
) -> None:
    command = UpdateTrainingDayCommand(day_id=1, workout_id=1)
    mock_use_case.side_effect = RuntimeError("Something went wrong")

    with pytest.raises(RuntimeError):
        await cached_use_case(command)

    mock_use_case.assert_awaited_once_with(command=command)
    mock_training_day_cache.delete.assert_not_awaited()
    mock_workout_cache.delete.assert_not_awaited()
