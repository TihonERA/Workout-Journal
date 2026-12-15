from uuid import uuid4

import pytest

from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fakes.fake_workout_reader import FakeWorkoutReader
from src.tests.unit.trainings.workout.helpers import assert_same_workouts
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.application.queries.get_workout import (
    GetWorkoutUseCase,
)


@pytest.fixture
def use_case(workout_reader: FakeWorkoutReader) -> GetWorkoutUseCase:
    return GetWorkoutUseCase(workout_reader)


async def test_success(
    workout_factory: WorkoutFactory, use_case: GetWorkoutUseCase
) -> None:
    workout = await workout_factory.create_workout()
    assert workout.id is not None

    fetched_workout = await use_case(user_id=workout.user_id, workout_id=workout.id)

    assert fetched_workout is not None

    assert_same_workouts(workout, fetched_workout)


async def test_not_found(use_case: GetWorkoutUseCase) -> None:
    UNKNOWN_WORKOUT_ID = -1
    UNKNOWN_USER_ID = uuid4()

    with pytest.raises(WorkoutNotFoundError):
        await use_case(user_id=UNKNOWN_USER_ID, workout_id=UNKNOWN_WORKOUT_ID)
