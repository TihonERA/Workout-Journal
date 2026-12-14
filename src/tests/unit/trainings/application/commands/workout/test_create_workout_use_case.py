from uuid import uuid4

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.fakes.fake_workout_repository import (
    FakeWorkoutRepository,
)
from src.trainings.application.commands.workouts.create_workout import (
    CreateWorkoutUseCase,
)
from src.trainings.application.dto.workout import CreateWorkoutCommand


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork) -> CreateWorkoutUseCase:
    return CreateWorkoutUseCase(unit_of_work=fake_uow)


async def test_create_success(
    use_case: CreateWorkoutUseCase,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    command = CreateWorkoutCommand(
        user_id=uuid4(),
        name="workout",
    )

    result = await use_case(command=command)

    assert result.id is not None
    workout = await workout_repo.get(result.id)
    assert workout is not None
    assert command.name == workout.name.value
    assert command.description == workout.description
    assert command.public == workout.public
    assert fake_uow.committed
