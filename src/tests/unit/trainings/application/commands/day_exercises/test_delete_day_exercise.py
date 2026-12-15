from uuid import uuid4

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fakes.fake_workout_repository import FakeWorkoutRepository
from src.tests.unit.trainings.helpers import make_day_exercise, make_training_day
from src.trainings.application.commands.day_exercises.delete_day_exercise import (
    DeleteDayExercise,
)
from src.trainings.application.dto.day_exercise import DeleteDayExerciseCommand
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.domain.exceptions.training_day import TrainingDayNotFoundError
from src.trainings.domain.exceptions.workout import WorkoutAccessDenied


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> DeleteDayExercise:
    return DeleteDayExercise(fake_uow)


async def test_success(
    workout_factory: WorkoutFactory,
    use_case: DeleteDayExercise,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    exercise_id = 1
    workout = await workout_factory.create_workout()
    await workout_factory.add_days_in_workout(
        workout=workout,
        days=[
            make_training_day(
                day_exercises=[make_day_exercise(exercise_id=exercise_id)]
            )
        ],
    )
    day = workout.training_days[0]
    assert workout.id is not None
    assert day.id is not None
    command = DeleteDayExerciseCommand(
        user_id=workout.user_id,
        workout_id=workout.id,
        day_id=day.id,
        exercise_id=exercise_id,
    )

    await use_case(command=command)

    workout = await workout_repo.get(id=workout.id)
    assert workout is not None
    day = workout.training_days[0]
    assert len(day.day_exercises) == 0
    assert fake_uow.committed


async def test_workout_not_found(use_case: DeleteDayExercise) -> None:
    unknown_user_id = uuid4()
    unknown_workout_id = -1
    unknown_day_id = -1
    command = DeleteDayExerciseCommand(
        user_id=unknown_user_id,
        workout_id=unknown_workout_id,
        day_id=unknown_day_id,
        exercise_id=1,
    )

    with pytest.raises(WorkoutNotFoundError):
        await use_case(command=command)


async def test_not_found(
    workout_factory: WorkoutFactory, use_case: DeleteDayExercise
) -> None:
    unknown_day_id = -1
    workout = await workout_factory.create_workout()
    assert workout.id is not None
    command = DeleteDayExerciseCommand(
        user_id=workout.user_id,
        workout_id=workout.id,
        day_id=unknown_day_id,
        exercise_id=1,
    )

    with pytest.raises(TrainingDayNotFoundError):
        await use_case(command=command)


async def test_access_denied(
    workout_factory: WorkoutFactory,
    use_case: DeleteDayExercise,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    random_user_id = uuid4()
    exercise_id = 1
    workout = await workout_factory.create_workout()
    await workout_factory.add_days_in_workout(
        workout=workout,
        days=[
            make_training_day(
                day_exercises=[make_day_exercise(exercise_id=exercise_id)]
            )
        ],
    )
    day = workout.training_days[0]
    assert workout.id is not None
    assert day.id is not None
    command = DeleteDayExerciseCommand(
        user_id=random_user_id,
        workout_id=workout.id,
        day_id=day.id,
        exercise_id=exercise_id,
    )

    with pytest.raises(WorkoutAccessDenied):
        await use_case(command=command)

    workout = await workout_repo.get(id=workout.id)
    assert workout is not None
    day = workout.training_days[0]
    assert len(day.day_exercises) == 1
    assert not fake_uow.committed
