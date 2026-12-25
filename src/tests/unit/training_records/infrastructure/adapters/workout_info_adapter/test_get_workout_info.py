from unittest.mock import AsyncMock

import pytest

from src.tests.unit.constants import DEFAULT_NAME_TEXT
from src.tests.unit.training_records.constants import (
    DEFAULT_EXERCISE_ID,
    DEFAULT_EXERCISE_ORDER,
    DEFAULT_USER_ID,
)
from src.tests.unit.training_records.factories import make_workout_exercise_info
from src.training_records.application.dto import WorkoutInfo
from src.training_records.application.exceptions import (
    WorkoutDayInfoNotFoundError,
    WorkoutInfoNotFoundError,
)
from src.training_records.infrastructure.adapters.workout_info_adapter import (
    WorkoutInfoAdapter,
)
from src.trainings.application.dto.day_exercise import DayExerciseReadDTO
from src.trainings.application.dto.training_day import TrainingDayReadDTO
from src.trainings.application.dto.workout import WorkoutReadDTO
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.application.ports.use_cases.workout import IGetWorkout


@pytest.fixture
def mock_get_workout() -> AsyncMock:
    return AsyncMock(spec=IGetWorkout)


@pytest.fixture
def adapter(mock_get_workout: AsyncMock) -> WorkoutInfoAdapter:
    return WorkoutInfoAdapter(get_workout=mock_get_workout)


DEFAULT_WORKOUT_ID = 1
DEFAULT_DESCRIPTION = "description"
DEFAULT_PUBLIC = False

DEFAULT_DAY_ID = 1
DEFAULT_DAY_ORDER = 1


async def test_success(
    mock_get_workout: AsyncMock, adapter: WorkoutInfoAdapter
) -> None:
    mock_get_workout.return_value = WorkoutReadDTO(
        id=DEFAULT_WORKOUT_ID,
        user_id=DEFAULT_USER_ID,
        name=DEFAULT_NAME_TEXT,
        description=DEFAULT_DESCRIPTION,
        public=DEFAULT_PUBLIC,
        training_days=[
            TrainingDayReadDTO(
                id=DEFAULT_DAY_ID,
                workout_id=DEFAULT_WORKOUT_ID,
                name=DEFAULT_NAME_TEXT,
                day_order=DEFAULT_DAY_ORDER,
                day_exercises=[
                    DayExerciseReadDTO(
                        day_id=DEFAULT_DAY_ID,
                        exercise_id=DEFAULT_EXERCISE_ID,
                        exercise_order=DEFAULT_EXERCISE_ORDER,
                    )
                ],
            )
        ],
    )
    expected = WorkoutInfo(
        name=DEFAULT_NAME_TEXT, exercises=[make_workout_exercise_info()]
    )

    result = await adapter.get_workout_info(
        user_id=DEFAULT_USER_ID, workout_id=DEFAULT_WORKOUT_ID, day_id=DEFAULT_DAY_ID
    )

    assert result == expected
    mock_get_workout.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID, workout_id=DEFAULT_WORKOUT_ID
    )


async def test_workout_info_not_found(
    mock_get_workout: AsyncMock, adapter: WorkoutInfoAdapter
) -> None:
    mock_get_workout.side_effect = WorkoutNotFoundError(workout_id=DEFAULT_WORKOUT_ID)

    with pytest.raises(WorkoutInfoNotFoundError):
        await adapter.get_workout_info(
            user_id=DEFAULT_USER_ID,
            workout_id=DEFAULT_WORKOUT_ID,
            day_id=DEFAULT_DAY_ID,
        )

    mock_get_workout.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID, workout_id=DEFAULT_WORKOUT_ID
    )


async def test_workout_day_info_not_found(
    mock_get_workout: AsyncMock, adapter: WorkoutInfoAdapter
) -> None:
    mock_get_workout.return_value = WorkoutReadDTO(
        id=DEFAULT_WORKOUT_ID,
        user_id=DEFAULT_USER_ID,
        name=DEFAULT_NAME_TEXT,
        description=DEFAULT_DESCRIPTION,
        public=DEFAULT_PUBLIC,
        training_days=[],
    )

    with pytest.raises(WorkoutDayInfoNotFoundError):
        await adapter.get_workout_info(
            user_id=DEFAULT_USER_ID,
            workout_id=DEFAULT_WORKOUT_ID,
            day_id=DEFAULT_DAY_ID,
        )

    mock_get_workout.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID, workout_id=DEFAULT_WORKOUT_ID
    )
