import pytest

from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.training_day.factories.training_day_factories import (
    TrainingDayFactory,
)
from src.tests.unit.trainings.training_day.fake_objects.fake_training_day_repository import (
    FakeTrainingDayRepository,
)
from src.tests.unit.trainings.training_day.helpers import assert_same_tr_days
from src.trainings.training_day.application.use_cases.delete_training_day import (
    DeleteTrainingDayUseCase,
)
from src.trainings.training_day.domain.exceptions.training_day_exceptions import (
    TrainingDayAccessDenied,
)


async def test_success(
    tr_day_factory: TrainingDayFactory,
    delete_training_day_use_case: DeleteTrainingDayUseCase,
    tr_day_repo: FakeTrainingDayRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    training_day = await tr_day_factory.create_tr_day()

    assert training_day.id is not None

    await delete_training_day_use_case(
        workout_id=training_day.workout_id, day_id=training_day.id
    )

    deleted_training_day = await tr_day_repo.get(training_day.id)

    assert deleted_training_day is None
    assert fake_uow.committed


async def test_access_denied(
    tr_day_factory: TrainingDayFactory,
    delete_training_day_use_case: DeleteTrainingDayUseCase,
    tr_day_repo: FakeTrainingDayRepository,
    fake_uow: FakeUnitOfWork,
) -> None:
    workout_id = 1
    different_workout_id = -1

    training_day = await tr_day_factory.create_tr_day(workout_id=workout_id)

    assert training_day.id is not None

    with pytest.raises(TrainingDayAccessDenied):
        await delete_training_day_use_case(
            workout_id=different_workout_id,
            day_id=training_day.id,
        )

    fetched_training_day = await tr_day_repo.get(training_day.id)

    assert fetched_training_day is not None

    assert_same_tr_days(training_day, fetched_training_day)

    assert not fake_uow.committed
