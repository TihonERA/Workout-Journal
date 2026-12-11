import pytest

from src.tests.unit.trainings.workout.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.workout.helpers import assert_same_workouts
from src.trainings.workout.application.use_cases.get_workout import (
    GetWorkoutUseCase,
)
from src.trainings.workout.domain.exceptions.workout_exceptions import (
    WorkoutNotFound,
)


async def test_success(
    workout_factory: WorkoutFactory, get_workout_use_case: GetWorkoutUseCase
) -> None:
    workout = await workout_factory.create_workout()
    assert workout.id is not None

    fetched_workout = await get_workout_use_case(workout.id)

    assert fetched_workout is not None

    assert_same_workouts(workout, fetched_workout)


async def test_not_found(get_workout_use_case: GetWorkoutUseCase) -> None:
    UNKNOWN_WORKOUT_ID = -1

    with pytest.raises(WorkoutNotFound):
        await get_workout_use_case(workout_id=UNKNOWN_WORKOUT_ID)
