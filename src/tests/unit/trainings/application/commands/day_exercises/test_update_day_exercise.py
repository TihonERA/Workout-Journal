from uuid import uuid4

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fakes.fake_workout_repository import FakeWorkoutRepository
from src.tests.unit.trainings.helpers import make_day_exercise, make_training_day
from src.trainings.application.commands.day_exercises.update_day_exercise import (
    UpdateDayExercise,
)
from src.trainings.application.dto.day_exercise import UpdateDayExerciseCommand
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.domain.exceptions.training_day import TrainingDayNotFoundError
from src.trainings.domain.exceptions.workout import WorkoutAccessDenied
from src.trainings.domain.models.day_exercise import DayExercise


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> UpdateDayExercise:
    return UpdateDayExercise(fake_uow)


def get_day_exercise(exercise_id: int, exercises: list[DayExercise]) -> DayExercise:
    for exercise in exercises:
        if exercise.exercise_id == exercise_id:
            return exercise

    raise


async def test_success(
    workout_factory: WorkoutFactory,
    use_case: UpdateDayExercise,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    exercise_id = 1
    workout = await workout_factory.create_workout()
    await workout_factory.add_days_in_workout(
        workout=workout,
        days=[
            make_training_day(
                day_exercises=[
                    make_day_exercise(exercise_id=exercise_id, exercise_order=1),
                    make_day_exercise(exercise_id=2, exercise_order=2),
                ]
            )
        ],
    )
    day = workout.training_days[0]
    assert workout.id is not None
    assert day.id is not None
    command = UpdateDayExerciseCommand(
        user_id=workout.user_id,
        workout_id=workout.id,
        day_id=day.id,
        exercise_id=exercise_id,
        exercise_order=2,
    )

    await use_case(command=command)

    workout = await workout_repo.get(id=workout.id)
    assert workout is not None
    day = workout.training_days[0]
    exercise = get_day_exercise(exercise_id=exercise_id, exercises=day.day_exercises)
    assert exercise.exercise_order.value == command.exercise_order
    assert fake_uow.committed


async def test_workout_not_found(use_case: UpdateDayExercise) -> None:
    command = UpdateDayExerciseCommand(
        user_id=uuid4(), workout_id=-1, day_id=-1, exercise_id=1, exercise_order=1
    )

    with pytest.raises(WorkoutNotFoundError):
        await use_case(command=command)


async def test_not_found(
    workout_factory: WorkoutFactory, use_case: UpdateDayExercise
) -> None:
    workout = await workout_factory.create_workout()
    assert workout.id is not None

    command = UpdateDayExerciseCommand(
        user_id=workout.user_id,
        workout_id=workout.id,
        day_id=-1,
        exercise_id=1,
        exercise_order=1,
    )

    with pytest.raises(TrainingDayNotFoundError):
        await use_case(command=command)


async def test_access_denied(
    workout_factory: WorkoutFactory,
    use_case: UpdateDayExercise,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    random_user_id = uuid4()
    exercise_id = 1
    exercise_order = 1
    workout = await workout_factory.create_workout()
    await workout_factory.add_days_in_workout(
        workout=workout,
        days=[
            make_training_day(
                day_exercises=[
                    make_day_exercise(exercise_id=exercise_id, exercise_order=1),
                    make_day_exercise(exercise_id=2, exercise_order=2),
                ]
            )
        ],
    )
    day = workout.training_days[0]
    assert workout.id is not None
    assert day.id is not None
    command = UpdateDayExerciseCommand(
        user_id=random_user_id,
        workout_id=workout.id,
        day_id=day.id,
        exercise_id=exercise_id,
        exercise_order=2,
    )

    with pytest.raises(WorkoutAccessDenied):
        await use_case(command=command)

    workout = await workout_repo.get(id=workout.id)
    assert workout is not None
    day = workout.training_days[0]
    exercise = get_day_exercise(exercise_id=exercise_id, exercises=day.day_exercises)
    assert exercise.exercise_order.value == exercise_order
    assert not fake_uow.committed
