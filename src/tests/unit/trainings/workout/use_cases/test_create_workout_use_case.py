from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.workout.factories.workout_factories import (
    WorkoutDTOFactory,
)
from src.tests.unit.trainings.workout.fake_objects.fake_workout_repository import (
    FakeWorkoutRepository,
)
from src.trainings.workout.application.use_cases.create_workout import (
    CreateWorkoutUseCase,
)


async def test_create_success(
    create_workout_use_case: CreateWorkoutUseCase,
    workout_dto_factory: WorkoutDTOFactory,
    workout_repo: FakeWorkoutRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    command = workout_dto_factory.make_create_workout_command()

    workout = await create_workout_use_case(command)

    assert workout.id is not None

    workout = await workout_repo.get(workout.id)

    assert workout is not None

    assert command.name == workout.name.value
    assert command.description == workout.description
    assert command.public == workout.public

    assert fake_uow.committed
