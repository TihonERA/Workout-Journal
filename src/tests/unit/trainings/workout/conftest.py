import pytest
from faker import Faker

from src.tests.unit.fake_objects.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.trainings.workout.factories.workout_cache_factories import (
    WorkoutCacheFactory,
)
from src.tests.unit.trainings.workout.factories.workout_factories import (
    WorkoutDTOFactory,
    WorkoutFactory,
)
from src.tests.unit.trainings.workout.fake_objects.fake_workout_cache import (
    FakeWorkoutCache,
)
from src.tests.unit.trainings.workout.fake_objects.fake_workout_reader import (
    FakeWorkoutReader,
)
from src.tests.unit.trainings.workout.fake_objects.fake_workout_repository import (
    FakeWorkoutRepository,
)
from src.trainings.workout.application.use_cases.create_workout import (
    CreateWorkoutUseCase,
)
from src.trainings.workout.application.use_cases.delete_workout import (
    DeleteWorkoutUseCase,
)
from src.trainings.workout.application.use_cases.get_workout import GetWorkoutUseCase
from src.trainings.workout.application.use_cases.update_workout import (
    UpdateWorkoutUseCase,
)


@pytest.fixture
def workout_factory(
    workout_repo: FakeWorkoutRepository, faker: Faker
) -> WorkoutFactory:
    return WorkoutFactory(workout_repo, faker)


@pytest.fixture
def workout_cache() -> FakeWorkoutCache:
    return FakeWorkoutCache()


@pytest.fixture
def workout_cache_factory(workout_cache: FakeWorkoutCache) -> WorkoutCacheFactory:
    return WorkoutCacheFactory(workout_cache)


@pytest.fixture
def workout_reader(storage) -> FakeWorkoutReader:
    return FakeWorkoutReader(storage)


@pytest.fixture
def create_workout_use_case(fake_uow: FakeUnitOfWork) -> CreateWorkoutUseCase:
    return CreateWorkoutUseCase(fake_uow)


@pytest.fixture
def delete_workout_use_case(fake_uow: FakeUnitOfWork) -> DeleteWorkoutUseCase:
    return DeleteWorkoutUseCase(fake_uow)


@pytest.fixture
def get_workout_use_case(workout_reader: FakeWorkoutReader) -> GetWorkoutUseCase:
    return GetWorkoutUseCase(workout_reader)


@pytest.fixture
def update_workout_use_case(fake_uow: FakeUnitOfWork) -> UpdateWorkoutUseCase:
    return UpdateWorkoutUseCase(fake_uow)


@pytest.fixture
def workout_dto_factory(faker: Faker) -> WorkoutDTOFactory:
    return WorkoutDTOFactory(faker)
