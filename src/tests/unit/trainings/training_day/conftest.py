import pytest
from faker import Faker

from src.tests.unit.fake_objects.fake_training_day_repository import (
    FakeTrainingDayRepository,
)
from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.factories.training_day_factories import (
    TrainingDayDTOFactory,
    TrainingDayFactory,
)
from src.tests.unit.trainings.fake_objects.fake_workout_reader import FakeWorkoutReader
from src.trainings.application.use_cases.training_day.create_training_day import (
    CreateTrainingDayUseCase,
)
from src.trainings.application.use_cases.training_day.delete_training_day import (
    DeleteTrainingDayUseCase,
)
from src.trainings.application.use_cases.training_day.update_training_day import (
    UpdateTrainingDay,
)


@pytest.fixture
def tr_day_factory(
    tr_day_repo: FakeTrainingDayRepository,
    faker: Faker,
) -> TrainingDayFactory:
    return TrainingDayFactory(tr_day_repo, faker)


@pytest.fixture
def tr_day_dto_factory(faker: Faker) -> TrainingDayDTOFactory:
    return TrainingDayDTOFactory(faker)


@pytest.fixture
def create_training_day_use_case(
    workout_reader: FakeWorkoutReader, fake_uow: FakeUnitOfWork
) -> CreateTrainingDayUseCase:
    return CreateTrainingDayUseCase(
        workout_reader=workout_reader, unit_of_work=fake_uow
    )


@pytest.fixture
def delete_training_day_use_case(fake_uow: FakeUnitOfWork) -> DeleteTrainingDayUseCase:
    return DeleteTrainingDayUseCase(fake_uow)


@pytest.fixture
def update_training_day_use_case(fake_uow: FakeUnitOfWork) -> UpdateTrainingDay:
    return UpdateTrainingDay(fake_uow)
