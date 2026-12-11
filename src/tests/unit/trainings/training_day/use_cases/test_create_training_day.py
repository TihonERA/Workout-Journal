from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.training_day.factories.training_day_factories import (
    TrainingDayDTOFactory,
)
from src.tests.unit.trainings.training_day.fake_objects.fake_training_day_repository import (
    FakeTrainingDayRepository,
)
from src.trainings.training_day.application.use_cases.create_training_day import (
    CreateTrainingDayUseCase,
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
