from unittest.mock import AsyncMock

import pytest

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.training_day.application.decorators.caches.create_training_day import (
    CachedCreateTrainingDayUseCase,
)
from src.trainings.training_day.application.dto import CreateTrainingDayCommand
from src.trainings.training_day.application.ports import (
    ICreateTrainingDayUseCase,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay
from src.trainings.training_day.domain.value_objects.day_order import DayOrder
from src.trainings.workout.application.ports import IWorkoutCache


@pytest.fixture
def mock_use_case() -> AsyncMock:
    return AsyncMock(spec=ICreateTrainingDayUseCase)


@pytest.fixture
def mock_workout_cache() -> AsyncMock:
    return AsyncMock(spec=IWorkoutCache)


@pytest.fixture
def cached_use_case(
    mock_use_case: ICreateTrainingDayUseCase,
    mock_workout_cache: IWorkoutCache,
) -> CachedCreateTrainingDayUseCase:
    return CachedCreateTrainingDayUseCase(mock_use_case, mock_workout_cache)


async def test_success(
    cached_use_case: CachedCreateTrainingDayUseCase,
    mock_use_case: AsyncMock,
    mock_workout_cache: AsyncMock,
) -> None:
    workout_id = 1
    name = "Legs"
    day_order = 1

    command = CreateTrainingDayCommand(
        workout_id=workout_id, name=name, day_order=day_order
    )
    expected_training_day = TrainingDay(
        id=10,
        workout_id=workout_id,
        name=EntityTitle(name),
        day_order=DayOrder(day_order),
        day_exercises=[],
    )
    mock_use_case.return_value = expected_training_day

    result = await cached_use_case(command=command)

    assert result == expected_training_day
    mock_use_case.assert_awaited_once_with(command=command)
    mock_workout_cache.delete.assert_awaited_once_with(id=workout_id)


async def test_does_not_invalidate_cache_on_error(
    cached_use_case: CachedCreateTrainingDayUseCase,
    mock_use_case: AsyncMock,
    mock_workout_cache: AsyncMock,
) -> None:
    command = CreateTrainingDayCommand(workout_id=1, name="Legs", day_order=1)

    mock_use_case.side_effect = RuntimeError("Something went wrong")

    with pytest.raises(RuntimeError, match="Something went wrong"):
        await cached_use_case(command=command)

    mock_use_case.assert_awaited_once_with(command=command)
    mock_workout_cache.delete.assert_not_awaited()
