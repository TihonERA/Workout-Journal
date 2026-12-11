from unittest.mock import AsyncMock

import pytest

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.training_day.application.decorators.caches.day_exercises.update_day_exercise import (
    CachedUpdateDayExerciseUseCase,
)
from src.trainings.training_day.application.dto import UpdateDayExerciseCommand
from src.trainings.training_day.application.ports import (
    ICreateDayExerciseUseCase,
    ITrainingDayCache,
)
from src.trainings.training_day.domain.day_exercise_model import DayExercise
from src.trainings.training_day.domain.training_day_model import TrainingDay
from src.trainings.training_day.domain.value_objects.day_order import DayOrder
from src.trainings.training_day.domain.value_objects.exercise_order import ExerciseOrder


@pytest.fixture
def mock_use_case() -> AsyncMock:
    return AsyncMock(spec=ICreateDayExerciseUseCase)


@pytest.fixture
def mock_training_day_cache() -> AsyncMock:
    return AsyncMock(spec=ITrainingDayCache)


@pytest.fixture
def cached_use_case(
    mock_use_case: AsyncMock, mock_training_day_cache: AsyncMock
) -> CachedUpdateDayExerciseUseCase:
    return CachedUpdateDayExerciseUseCase(
        use_case=mock_use_case, training_day_cache=mock_training_day_cache
    )


async def test_success(
    mock_use_case: AsyncMock,
    cached_use_case: CachedUpdateDayExerciseUseCase,
    mock_training_day_cache: AsyncMock,
) -> None:
    workout_id = 10
    day_id = 1
    exercise_id = 1
    exercise_order = 1

    day_exercise = DayExercise(
        day_id=day_id,
        exercise_id=exercise_id,
        exercise_order=ExerciseOrder(exercise_order),
    )
    training_day = TrainingDay(
        id=day_id,
        workout_id=workout_id,
        name=EntityTitle("Legs"),
        day_order=DayOrder(1),
        day_exercises=[day_exercise],
    )

    mock_use_case.return_value = training_day

    command = UpdateDayExerciseCommand(
        workout_id=workout_id,
        day_id=day_id,
        exercise_id=exercise_id,
        exercise_order=exercise_order,
    )

    result = await cached_use_case(command=command)

    assert result == training_day
    mock_use_case.assert_awaited_once_with(command=command)
    mock_training_day_cache.delete.assert_awaited_once_with(id=day_id)


async def test_does_not_invalidate_on_error(
    mock_use_case: AsyncMock,
    cached_use_case: CachedUpdateDayExerciseUseCase,
    mock_training_day_cache: AsyncMock,
) -> None:
    command = UpdateDayExerciseCommand(
        workout_id=10, day_id=1, exercise_id=1, exercise_order=1
    )

    mock_use_case.side_effect = RuntimeError("Something went wrong")

    with pytest.raises(RuntimeError, match="Something went wrong"):
        await cached_use_case(command=command)

    mock_use_case.assert_awaited_once_with(command=command)
    mock_training_day_cache.delete.assert_not_awaited()
