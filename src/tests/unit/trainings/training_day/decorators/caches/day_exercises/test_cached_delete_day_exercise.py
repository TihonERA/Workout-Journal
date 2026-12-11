from unittest.mock import AsyncMock

import pytest

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.training_day.application.decorators.caches.day_exercises.delete_day_exercise import (
    CachedDeleteDayExerciseUseCase,
)
from src.trainings.training_day.application.ports import (
    ICreateDayExerciseUseCase,
    ITrainingDayCache,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay
from src.trainings.training_day.domain.value_objects.day_order import DayOrder


@pytest.fixture
def mock_use_case() -> AsyncMock:
    return AsyncMock(spec=ICreateDayExerciseUseCase)


@pytest.fixture
def mock_training_day_cache() -> AsyncMock:
    return AsyncMock(spec=ITrainingDayCache)


@pytest.fixture
def cached_use_case(
    mock_use_case: AsyncMock, mock_training_day_cache: AsyncMock
) -> CachedDeleteDayExerciseUseCase:
    return CachedDeleteDayExerciseUseCase(
        use_case=mock_use_case, training_day_cache=mock_training_day_cache
    )


async def test_success(
    mock_use_case: AsyncMock,
    cached_use_case: CachedDeleteDayExerciseUseCase,
    mock_training_day_cache: AsyncMock,
) -> None:
    day_id = 1
    workout_id = 10
    exercise_id = 1

    training_day = TrainingDay(
        id=day_id,
        workout_id=workout_id,
        name=EntityTitle("Legs"),
        day_order=DayOrder(1),
        day_exercises=[],
    )

    mock_use_case.return_value = training_day

    result = await cached_use_case(
        workout_id=workout_id, day_id=day_id, exercise_id=exercise_id
    )

    assert result == training_day
    mock_use_case.assert_awaited_once_with(
        workout_id=workout_id, day_id=day_id, exercise_id=exercise_id
    )
    mock_training_day_cache.delete.assert_awaited_once_with(id=day_id)


async def test_does_not_invalidate_on_error(
    mock_use_case: AsyncMock,
    cached_use_case: CachedDeleteDayExerciseUseCase,
    mock_training_day_cache: AsyncMock,
) -> None:
    workout_id = 10
    day_id = 1
    exercise_id = 1

    mock_use_case.side_effect = RuntimeError("Something went wrong")

    with pytest.raises(RuntimeError, match="Something went wrong"):
        await cached_use_case(
            workout_id=workout_id, day_id=day_id, exercise_id=exercise_id
        )

    mock_use_case.assert_awaited_once_with(
        workout_id=workout_id, day_id=day_id, exercise_id=exercise_id
    )
    mock_training_day_cache.delete.assert_not_awaited()
