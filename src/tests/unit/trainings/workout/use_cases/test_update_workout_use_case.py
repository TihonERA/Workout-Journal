from uuid import uuid4

import pytest

from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.workout.factories.workout_factories import (
    WorkoutDTOFactory,
    WorkoutFactory,
)
from src.tests.unit.trainings.workout.fake_objects.fake_workout_repository import (
    FakeWorkoutRepository,
)
from src.trainings.workout.application.use_cases.update_workout import (
    UpdateWorkoutUseCase,
)
from src.trainings.workout.domain.exceptions.workout_exceptions import (
    WorkoutAccessDenied,
    WorkoutNotFound,
)


async def test_success(
    workout_dto_factory: WorkoutDTOFactory,
    update_workout_use_case: UpdateWorkoutUseCase,
    workout_repo: FakeWorkoutRepository,
    workout_factory: WorkoutFactory,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout = await workout_factory.create_workout()
    workout_id = workout.id

    assert workout_id is not None

    command = workout_dto_factory.make_update_workout_command(
        user_id=workout.user_id,
        workout_id=workout_id,
        name="new_name",
        description="new_desc",
        public=True,
    )

    assert command.name is not None

    await update_workout_use_case(command)

    workout = await workout_repo.get(workout_id)

    assert workout is not None

    assert command.name == workout.name.value
    assert command.description == workout.description
    assert command.public == workout.public

    assert fake_uow.committed


@pytest.mark.parametrize(
    "update_kwargs, expected_values",
    [
        pytest.param(
            {"name": "new_name"},
            {"name": "new_name", "description": "initial description", "public": False},
            id="partial_name",
        ),
        pytest.param(
            {"description": "new_description"},
            {"name": "initial name", "description": "new_description", "public": False},
            id="partial_description",
        ),
        pytest.param(
            {"public": True},
            {
                "name": "initial name",
                "description": "initial description",
                "public": True,
            },
        ),
    ],
)
async def test_partial_update(
    workout_factory: WorkoutFactory,
    workout_dto_factory: WorkoutDTOFactory,
    update_workout_use_case: UpdateWorkoutUseCase,
    workout_repo: FakeWorkoutRepository,
    update_kwargs: dict,
    expected_values: dict,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout = await workout_factory.create_workout(
        name="initial name", description="initial description", public=False
    )
    workout_id = workout.id

    assert workout_id is not None

    command = workout_dto_factory.make_update_workout_command(
        user_id=workout.user_id, workout_id=workout_id, **update_kwargs
    )

    await update_workout_use_case(command)

    updated_workout = await workout_repo.get(workout_id)

    assert updated_workout is not None

    assert updated_workout.name.value == expected_values["name"]
    assert updated_workout.description == expected_values["description"]
    assert updated_workout.public == expected_values["public"]

    assert fake_uow.committed


async def test_not_found(
    workout_dto_factory: WorkoutDTOFactory,
    update_workout_use_case: UpdateWorkoutUseCase,
) -> None:
    UNKNOWN_WORKOUT_ID = -1

    command = workout_dto_factory.make_update_workout_command(
        user_id=uuid4(), workout_id=UNKNOWN_WORKOUT_ID
    )

    with pytest.raises(WorkoutNotFound):
        await update_workout_use_case(command)


async def test_access_denied(
    workout_repo: FakeWorkoutRepository,
    workout_dto_factory: WorkoutDTOFactory,
    update_workout_use_case: UpdateWorkoutUseCase,
    workout_factory: WorkoutFactory,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout = await workout_factory.create_workout()
    workout_id = workout.id

    assert workout_id is not None

    workout = await workout_repo.get(workout_id)

    assert workout is not None

    command = workout_dto_factory.make_update_workout_command(
        user_id=uuid4(), workout_id=workout_id
    )

    with pytest.raises(WorkoutAccessDenied):
        await update_workout_use_case(command)

    workout_after_update = await workout_repo.get(workout_id)

    assert workout_after_update is not None

    assert workout.name.value == workout_after_update.name.value
    assert workout.description == workout_after_update.description
    assert workout.public == workout_after_update.public

    assert not fake_uow.committed
