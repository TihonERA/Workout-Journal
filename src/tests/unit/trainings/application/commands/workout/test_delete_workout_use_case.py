from uuid import uuid4

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.fakes.fake_workout_repository import FakeWorkoutRepository
from src.trainings.application.commands.workouts.delete_workout import (
    DeleteWorkoutUseCase,
)
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.domain.exceptions.workout import WorkoutAccessDenied


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> DeleteWorkoutUseCase:
    return DeleteWorkoutUseCase(fake_uow)


async def test_success(
    workout_factory: WorkoutFactory,
    use_case: DeleteWorkoutUseCase,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout = await workout_factory.create_workout()
    workout_id = workout.id

    assert workout_id is not None

    await use_case(workout.user_id, workout_id)

    assert await workout_repo.get(workout_id) is None

    assert fake_uow.committed


async def test_not_found(use_case: DeleteWorkoutUseCase) -> None:
    with pytest.raises(
        WorkoutNotFoundError,
        match="Workout with id: -1 was not found",
    ):
        await use_case(user_id=uuid4(), workout_id=-1)


async def test_access_denied(
    workout_factory: WorkoutFactory,
    use_case: DeleteWorkoutUseCase,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout = await workout_factory.create_workout()
    workout_id = workout.id

    assert workout_id is not None

    with pytest.raises(WorkoutAccessDenied, match="Access to this workout was denied"):
        await use_case(user_id=uuid4(), workout_id=workout_id)

    assert await workout_repo.get(workout_id) is not None

    assert not fake_uow.committed
