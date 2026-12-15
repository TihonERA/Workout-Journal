from uuid import uuid4

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fakes.fake_workout_repository import FakeWorkoutRepository
from src.tests.unit.trainings.helpers import make_training_day
from src.trainings.application.commands.day_exercises.add_day_exercise import (
    AddDayExercise,
)
from src.trainings.application.dto.day_exercise import AddDayExerciseCommand
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.domain.exceptions.training_day import TrainingDayNotFoundError
from src.trainings.domain.exceptions.workout import WorkoutAccessDenied


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> AddDayExercise:
    return AddDayExercise(fake_uow)


async def test_success(
    workout_factory: WorkoutFactory,
    use_case: AddDayExercise,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout = await workout_factory.create_workout()
    await workout_factory.add_days_in_workout(
        workout=workout, days=[make_training_day()]
    )
    day = workout.training_days[0]
    assert workout.id is not None
    assert day.id is not None
    command = AddDayExerciseCommand(
        user_id=workout.user_id,
        workout_id=workout.id,
        day_id=day.id,
        exercise_id=1,
        exercise_order=1,
    )

    await use_case(command)

    workout = await workout_repo.get(id=workout.id)
    assert workout is not None
    day = workout.training_days[0]
    assert len(day.day_exercises) == 1
    exercise = day.day_exercises[0]
    assert exercise.day_id == command.day_id
    assert exercise.exercise_id == command.exercise_id
    assert exercise.exercise_order.value == command.exercise_order
    assert fake_uow.committed


async def test_workout_not_found(use_case: AddDayExercise) -> None:
    unknown_user_id = uuid4()
    unknown_workout_id = -1
    unknown_day_id = -1
    command = AddDayExerciseCommand(
        user_id=unknown_user_id,
        workout_id=unknown_workout_id,
        day_id=unknown_day_id,
        exercise_id=1,
        exercise_order=1,
    )

    with pytest.raises(WorkoutNotFoundError):
        await use_case(command=command)


async def test_not_found(
    workout_factory: WorkoutFactory, use_case: AddDayExercise
) -> None:
    unknown_day_id = -1
    workout = await workout_factory.create_workout()
    assert workout.id is not None
    command = AddDayExerciseCommand(
        user_id=workout.user_id,
        workout_id=workout.id,
        day_id=unknown_day_id,
        exercise_id=1,
        exercise_order=1,
    )

    with pytest.raises(TrainingDayNotFoundError):
        await use_case(command=command)


async def test_access_denied(
    workout_factory: WorkoutFactory,
    use_case: AddDayExercise,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    unknown_user_id = uuid4()
    workout = await workout_factory.create_workout()
    await workout_factory.add_days_in_workout(
        workout=workout, days=[make_training_day()]
    )
    day = workout.training_days[0]
    assert workout.id is not None
    assert day.id is not None

    command = AddDayExerciseCommand(
        user_id=unknown_user_id,
        workout_id=workout.id,
        day_id=day.id,
        exercise_id=1,
        exercise_order=1,
    )

    with pytest.raises(WorkoutAccessDenied):
        await use_case(command)

    workout = await workout_repo.get(id=workout.id)
    assert workout is not None
    day = workout.training_days[0]
    assert len(day.day_exercises) == 0
    assert not fake_uow.committed
