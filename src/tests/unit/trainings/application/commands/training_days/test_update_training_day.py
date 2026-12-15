from uuid import uuid4

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fakes.fake_workout_repository import FakeWorkoutRepository
from src.tests.unit.trainings.helpers import make_training_day
from src.trainings.application.commands.training_days.update_training_day import (
    UpdateTrainingDay,
)
from src.trainings.application.dto.training_day import UpdateTrainingDayCommand
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.domain.exceptions.training_day import (
    TrainingDayNotFoundError,
)
from src.trainings.domain.exceptions.workout import WorkoutAccessDenied


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> UpdateTrainingDay:
    return UpdateTrainingDay(fake_uow)


async def test_success(
    workout_factory: WorkoutFactory,
    use_case: UpdateTrainingDay,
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

    command = UpdateTrainingDayCommand(
        user_id=workout.user_id,
        workout_id=workout.id,
        day_id=day.id,
        name="new_name",
        day_order=5,
    )

    await use_case(command)

    workout = await workout_repo.get(workout.id)
    assert workout is not None
    day = workout.training_days[0]
    assert command.name == day.name.value
    assert command.day_order == day.day_order.value
    assert fake_uow.committed


async def test_workout_not_found(use_case: UpdateTrainingDay) -> None:
    unknown_user_id = uuid4()
    unknown_workout_id = -1
    unknown_day_id = -1

    command = UpdateTrainingDayCommand(
        user_id=unknown_user_id,
        workout_id=unknown_workout_id,
        day_id=unknown_day_id,
    )

    with pytest.raises(
        WorkoutNotFoundError,
        match=f"Workout with id: {unknown_workout_id} was not found",
    ):
        await use_case(command)


async def test_day_not_found(
    workout_factory: WorkoutFactory,
    use_case: UpdateTrainingDay,
) -> None:
    workout = await workout_factory.create_workout()
    assert workout.id is not None
    unknown_training_day_id = -1

    command = UpdateTrainingDayCommand(
        user_id=workout.user_id,
        workout_id=workout.id,
        day_id=unknown_training_day_id,
        name="name",
    )

    with pytest.raises(
        TrainingDayNotFoundError,
        match=f"Day with id: {unknown_training_day_id} was not found",
    ):
        await use_case(command)


async def test_access_denied(
    workout_factory: WorkoutFactory,
    use_case: UpdateTrainingDay,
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

    command = UpdateTrainingDayCommand(
        user_id=random_user_id,
        day_id=day.id,
        workout_id=workout.id,
        name="new_name",
        day_order=3,
    )

    with pytest.raises(WorkoutAccessDenied, match="Access to this workout was denied"):
        await use_case(command)

    updated_workout = await workout_repo.get(id=workout.id)
    assert updated_workout is not None
    updated_day = updated_workout.training_days[0]
    assert updated_day.name.value == updated_day.name.value
    assert updated_day.day_order.value == updated_day.day_order.value
    assert not fake_uow.committed
