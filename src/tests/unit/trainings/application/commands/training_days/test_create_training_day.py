from uuid import uuid4

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fakes.fake_workout_repository import FakeWorkoutRepository
from src.trainings.application.commands.training_days.add_training_day import (
    AddTrainingDayUseCase,
)
from src.trainings.application.dto.training_day import AddTrainingDayCommand
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.domain.exceptions.workout import WorkoutAccessDenied


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> AddTrainingDayUseCase:
    return AddTrainingDayUseCase(unit_of_work=fake_uow)


async def test_success(
    workout_factory: WorkoutFactory,
    use_case: AddTrainingDayUseCase,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout = await workout_factory.create_workout()
    assert workout.id is not None
    command = AddTrainingDayCommand(
        user_id=workout.user_id, workout_id=workout.id, name="new_name", day_order=1
    )

    await use_case(command=command)

    updated_workout = await workout_repo.get(id=workout.id)
    assert updated_workout is not None
    day = updated_workout.training_days[0]
    assert command.workout_id == day.workout_id
    assert command.name == day.name.value
    assert command.day_order == day.day_order.value

    assert fake_uow.committed


async def test_workout_not_found(use_case: AddTrainingDayUseCase) -> None:
    unknown_user_id = uuid4()
    unknown_workout_id = -1
    command = AddTrainingDayCommand(
        user_id=unknown_user_id, workout_id=unknown_workout_id, name="name", day_order=1
    )

    with pytest.raises(WorkoutNotFoundError):
        await use_case(command=command)


async def test_access_denied(
    workout_factory: WorkoutFactory,
    use_case: AddTrainingDayUseCase,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    unknown_user_id = uuid4()
    workout = await workout_factory.create_workout()
    assert workout.id is not None
    command = AddTrainingDayCommand(
        user_id=unknown_user_id, workout_id=workout.id, name="name", day_order=1
    )

    with pytest.raises(WorkoutAccessDenied):
        await use_case(command=command)

    workout = await workout_repo.get(id=workout.id)
    assert workout is not None
    assert len(workout.training_days) == 0
    assert not fake_uow.committed
