import pytest

from src.tests.unit.fake_objects.fake_training_day_repository import (
    FakeTrainingDayRepository,
)
from src.tests.unit.trainings.factories.training_day_factories import (
    TrainingDayDTOFactory,
    TrainingDayFactory,
)
from src.trainings.application.ports.training_day import IUpdateTrainingDayUseCase
from src.trainings.domain.exceptions.training_day_exceptions import (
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


async def test_partial_name(
    tr_day_factory: TrainingDayFactory,
    tr_day_dto_factory: TrainingDayDTOFactory,
    update_training_day_use_case: IUpdateTrainingDayUseCase,
    tr_day_repo: FakeTrainingDayRepository,
) -> None:
    training_day = await tr_day_factory.create_tr_day()
    assert training_day.id is not None

    command = tr_day_dto_factory.make_update_tr_day_command(
        day_id=training_day.id, workout_id=training_day.workout_id, name="new_name"
    )

    await update_training_day_use_case(command)

    updated_training_day = await tr_day_repo.get(training_day.id)
    assert updated_training_day is not None

    assert command.name == updated_training_day.name.value

    assert training_day.day_order.value == updated_training_day.day_order.value


async def test_patrial_name(
    tr_day_factory: TrainingDayFactory,
    tr_day_dto_factory: TrainingDayDTOFactory,
    update_training_day_use_case: IUpdateTrainingDayUseCase,
    tr_day_repo: FakeTrainingDayRepository,
) -> None:
    training_day = await tr_day_factory.create_tr_day()
    assert training_day.id is not None

    command = tr_day_dto_factory.make_update_tr_day_command(
        day_id=training_day.id, workout_id=training_day.workout_id, day_order=5
    )

    await update_training_day_use_case(command)

    updated_training_day = await tr_day_repo.get(training_day.id)
    assert updated_training_day is not None

    assert command.day_order == updated_training_day.day_order.value

    assert training_day.name.value == updated_training_day.name.value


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
