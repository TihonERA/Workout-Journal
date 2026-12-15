from uuid import uuid4

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fakes.fake_workout_repository import FakeWorkoutRepository
from src.tests.unit.trainings.helpers import make_training_day
from src.trainings.application.commands.training_days.delete_training_day import (
    DeleteTrainingDay,
)
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.domain.exceptions.training_day import TrainingDayNotFoundError
from src.trainings.domain.exceptions.workout import WorkoutAccessDenied


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> DeleteTrainingDay:
    return DeleteTrainingDay(fake_uow)


async def test_success(
    workout_factory: WorkoutFactory,
    use_case: DeleteTrainingDay,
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

    await use_case(user_id=workout.user_id, workout_id=workout.id, day_id=day.id)

    workout = await workout_repo.get(id=workout.id)
    assert workout is not None
    assert len(workout.training_days) == 0
    assert fake_uow


async def test_workout_not_found(use_case: DeleteTrainingDay) -> None:
    unknown_user_id = uuid4()
    unknown_workout_id = -1
    unknown_day_id = -1

    with pytest.raises(WorkoutNotFoundError):
        await use_case(
            user_id=unknown_user_id,
            workout_id=unknown_workout_id,
            day_id=unknown_day_id,
        )


async def test_not_found(
    workout_factory: WorkoutFactory, use_case: DeleteTrainingDay
) -> None:
    workout = await workout_factory.create_workout()
    assert workout.id is not None
    unknown_day_id = -1

    with pytest.raises(TrainingDayNotFoundError):
        await use_case(
            user_id=workout.user_id, workout_id=workout.id, day_id=unknown_day_id
        )


async def test_access_denied(
    workout_factory: WorkoutFactory,
    use_case: DeleteTrainingDay,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    random_user_id = uuid4()

    workout = await workout_factory.create_workout()
    await workout_factory.add_days_in_workout(
        workout=workout, days=[make_training_day()]
    )
    day = workout.training_days[0]
    assert workout.id is not None
    assert day.id is not None

    with pytest.raises(WorkoutAccessDenied):
        await use_case(
            user_id=random_user_id,
            workout_id=workout.id,
            day_id=day.id,
        )

    workout = await workout_repo.get(id=workout.id)
    assert workout is not None
    assert len(workout.training_days) == 1
    assert not fake_uow.committed
