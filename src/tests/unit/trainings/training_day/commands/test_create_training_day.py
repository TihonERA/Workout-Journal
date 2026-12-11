from unittest.mock import AsyncMock

import pytest

from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.training_day.factories.training_day_factories import (
    TrainingDayDTOFactory,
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


async def test_success(
    tr_day_dto_factory: TrainingDayDTOFactory,
    create_training_day_use_case: CreateTrainingDayUseCase,
    tr_day_repo: FakeTrainingDayRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    command = tr_day_dto_factory.make_create_tr_day_command(
        workout_id=1, name="cool_name", day_order=1
    )

    training_day = await create_training_day_use_case(command)

    assert training_day.id is not None

    training_day = await tr_day_repo.get(training_day.id)

    assert training_day is not None

    assert command.workout_id == training_day.workout_id
    assert command.name == training_day.name.value
    assert command.day_order == training_day.day_order.value

    assert fake_uow.committed


async def test_order_conflict() -> None:
    unit_of_work = AsyncMock(spec=IUnitOfWorkTrainingDayCreator)
    use_case = CreateTrainingDayUseCase(unit_of_work=unit_of_work)
    unit_of_work.tr_day_repo.create.side_effect = TrainingDayUniqueConstraintError()
    command = CreateTrainingDayCommand(workout_id=10, name="day", day_order=1)

    with pytest.raises(TrainingDayOrderConflictError):
        await use_case(command=command)

    unit_of_work.commit.assert_not_awaited()
