from uuid import uuid4

import pytest

from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.workout.factories.workout_factories import WorkoutFactory
from src.tests.unit.trainings.workout.fake_objects.fake_workout_repository import (
    FakeWorkoutRepository,
)
from src.trainings.workout.application.use_cases.delete_workout import (
    DeleteWorkoutUseCase,
)
from src.trainings.workout.domain.exceptions.workout_exceptions import (
    WorkoutAccessDenied,
    WorkoutNotFound,
)


async def test_success(
    workout_factory: WorkoutFactory,
    delete_workout_use_case: DeleteWorkoutUseCase,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout = await workout_factory.create_workout()
    workout_id = workout.id

    assert workout_id is not None

    await delete_workout_use_case(workout.user_id, workout_id)

    assert await workout_repo.get(workout_id) is None

    assert fake_uow.committed


async def test_not_found(delete_workout_use_case: DeleteWorkoutUseCase) -> None:
    with pytest.raises(WorkoutNotFound):
        await delete_workout_use_case(user_id=uuid4(), workout_id=-1)


async def test_access_denied(
    workout_factory: WorkoutFactory,
    delete_workout_use_case: DeleteWorkoutUseCase,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout = await workout_factory.create_workout()
    workout_id = workout.id

    assert workout_id is not None

    with pytest.raises(WorkoutAccessDenied):
        await delete_workout_use_case(user_id=uuid4(), workout_id=workout_id)

    assert await workout_repo.get(workout_id) is not None

    assert not fake_uow.committed
