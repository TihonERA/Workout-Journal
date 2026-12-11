from unittest.mock import AsyncMock

import pytest

from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.training_day.factories.training_day_factories import (
    TrainingDayDTOFactory,
    TrainingDayFactory,
)
from src.tests.unit.trainings.training_day.fake_objects.fake_training_day_repository import (
    FakeTrainingDayRepository,
)
from src.trainings.training_day.application.commands.create_training_day import (
    CreateTrainingDayUseCase,
    IUnitOfWorkTrainingDayCreator,
)
from src.trainings.training_day.application.dto import CreateTrainingDayCommand
from src.trainings.training_day.application.exceptions import (
    TrainingDayOrderConflictError,
    TrainingDayUniqueConstraintError,
)
from src.trainings.training_day.application.ports import IUpdateTrainingDayUseCase
from src.trainings.training_day.domain.exceptions.training_day_exceptions import (
    TrainingDayAccessDenied,
    TrainingDayNotFound,
)


async def test_success(
    tr_day_factory: TrainingDayFactory,
    tr_day_dto_factory: TrainingDayDTOFactory,
    update_training_day_use_case: IUpdateTrainingDayUseCase,
    tr_day_repo: FakeTrainingDayRepository,
) -> None:
    training_day = await tr_day_factory.create_tr_day()
    assert training_day.id is not None

    command = tr_day_dto_factory.make_update_tr_day_command(
        day_id=training_day.id,
        workout_id=training_day.workout_id,
        name="new_name",
        day_order=5,
    )

    await update_training_day_use_case(command)

    training_day = await tr_day_repo.get(training_day.id)
    assert training_day is not None

    assert command.name == training_day.name.value
    assert command.day_order == training_day.day_order.value


@pytest.mark.parametrize(
    "update_kwargs, expected_values",
    [
        pytest.param(
            {"name": "new_name"},
            {"name": "new_name", "day_order": 1},
            id="partial_name",
        ),
        pytest.param(
            {"day_order": 5},
            {"name": "initial name", "day_order": 5},
            id="partial_day_order",
        ),
    ],
)
async def test_partial_update(
    tr_day_factory: TrainingDayFactory,
    tr_day_dto_factory: TrainingDayDTOFactory,
    update_training_day_use_case: IUpdateTrainingDayUseCase,
    tr_day_repo: FakeTrainingDayRepository,
    update_kwargs: dict,
    expected_values: dict,
    fake_uow: FakeUnitOfWork,
) -> None:
    training_day = await tr_day_factory.create_tr_day(name="initial name", day_order=1)
    assert training_day.id is not None

    command = tr_day_dto_factory.make_update_tr_day_command(
        day_id=training_day.id, workout_id=training_day.workout_id, **update_kwargs
    )

    await update_training_day_use_case(command)

    updated_training_day = await tr_day_repo.get(training_day.id)
    assert updated_training_day is not None

    assert updated_training_day.name.value == expected_values["name"]
    assert updated_training_day.day_order.value == expected_values["day_order"]

    assert fake_uow.committed


async def test_not_found(
    tr_day_dto_factory: TrainingDayDTOFactory,
    update_training_day_use_case: IUpdateTrainingDayUseCase,
) -> None:
    unknown_workout_id = -1
    unknown_training_day_id = -1

    command = tr_day_dto_factory.make_update_tr_day_command(
        unknown_training_day_id, unknown_workout_id
    )

    with pytest.raises(TrainingDayNotFound):
        await update_training_day_use_case(command)


async def test_access_denied(
    tr_day_factory: TrainingDayFactory,
    tr_day_dto_factory: TrainingDayDTOFactory,
    update_training_day_use_case: IUpdateTrainingDayUseCase,
    tr_day_repo: FakeTrainingDayRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    unknown_workout_id = -10
    workout_id = -1

    training_day = await tr_day_factory.create_tr_day(workout_id)
    assert training_day.id is not None

    command = tr_day_dto_factory.make_update_tr_day_command(
        day_id=training_day.id,
        workout_id=unknown_workout_id,
        name="new_name",
        day_order=3,
    )

    with pytest.raises(TrainingDayAccessDenied):
        await update_training_day_use_case(command)

    updated_training_day = await tr_day_repo.get(training_day.id)
    assert updated_training_day is not None

    assert training_day.name.value == updated_training_day.name.value
    assert training_day.day_order.value == updated_training_day.day_order.value

    assert not fake_uow.committed


async def test_order_conflict() -> None:
    unit_of_work = AsyncMock(spec=IUnitOfWorkTrainingDayCreator)
    use_case = CreateTrainingDayUseCase(unit_of_work=unit_of_work)
    unit_of_work.tr_day_repo.create.side_effect = TrainingDayUniqueConstraintError()
    command = CreateTrainingDayCommand(workout_id=10, name="day", day_order=1)

    with pytest.raises(TrainingDayOrderConflictError):
        await use_case(command=command)

    unit_of_work.commit.assert_not_awaited()
