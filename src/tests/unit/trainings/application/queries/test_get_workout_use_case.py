from uuid import uuid4

import pytest

from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fakes.fake_workout_reader import FakeWorkoutReader
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.application.queries.get_workout import (
    GetWorkout,
)


@pytest.fixture
def reader(storage: dict) -> GetWorkout:
    workout_reader = FakeWorkoutReader(storage=storage)
    return GetWorkout(workout_reader)


async def test_success(workout_factory: WorkoutFactory, reader: GetWorkout) -> None:
    workout = await workout_factory.create_workout()
    assert workout.id is not None

    fetched_workout = await reader(user_id=workout.user_id, workout_id=workout.id)

    assert fetched_workout is not None

    assert workout.id == fetched_workout.id
    assert workout.user_id == fetched_workout.user_id
    assert workout.name.value == fetched_workout.name
    assert workout.description == fetched_workout.description
    assert workout.public == fetched_workout.public
    assert workout.training_days == fetched_workout.training_days


async def test_not_found(reader: GetWorkout) -> None:
    UNKNOWN_WORKOUT_ID = -1
    UNKNOWN_USER_ID = uuid4()

    with pytest.raises(WorkoutNotFoundError):
        await reader(user_id=UNKNOWN_USER_ID, workout_id=UNKNOWN_WORKOUT_ID)
