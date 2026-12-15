from uuid import uuid4

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fakes.fake_workout_repository import FakeWorkoutRepository
from src.trainings.application.commands.workouts.update_workout import (
    UpdateWorkoutUseCase,
)
from src.trainings.application.dto.workout import UpdateWorkoutCommand
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.domain.exceptions.workout import WorkoutAccessDenied


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> UpdateWorkoutUseCase:
    return UpdateWorkoutUseCase(fake_uow)


async def test_success(
    workout_factory: WorkoutFactory,
    use_case: UpdateWorkoutUseCase,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout = await workout_factory.create_workout()
    workout_id = workout.id

    assert workout_id is not None

    command = UpdateWorkoutCommand(
        user_id=workout.user_id,
        workout_id=workout_id,
        name="new_name",
        description="new_desc",
        public=True,
    )

    assert command.name is not None

    await use_case(command)

    workout = await workout_repo.get(workout_id)

    assert workout is not None

    assert command.name == workout.name.value
    assert command.description == workout.description
    assert command.public == workout.public

    assert fake_uow.committed


async def test_not_found(
    use_case: UpdateWorkoutUseCase,
) -> None:
    UNKNOWN_WORKOUT_ID = -1

    command = UpdateWorkoutCommand(user_id=uuid4(), workout_id=UNKNOWN_WORKOUT_ID)

    with pytest.raises(
        WorkoutNotFoundError,
        match=f"Workout with id: {UNKNOWN_WORKOUT_ID} was not found",
    ):
        await use_case(command)


async def test_access_denied(
    workout_repo: FakeWorkoutRepository,
    use_case: UpdateWorkoutUseCase,
    workout_factory: WorkoutFactory,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout = await workout_factory.create_workout()
    workout_id = workout.id

    assert workout_id is not None

    workout = await workout_repo.get(workout_id)

    assert workout is not None

    command = UpdateWorkoutCommand(user_id=uuid4(), workout_id=workout_id)

    with pytest.raises(WorkoutAccessDenied, match="Access to this workout was denied"):
        await use_case(command)

    workout_after_update = await workout_repo.get(workout_id)

    assert workout_after_update is not None

    assert workout.name.value == workout_after_update.name.value
    assert workout.description == workout_after_update.description
    assert workout.public == workout_after_update.public

    assert not fake_uow.committed
