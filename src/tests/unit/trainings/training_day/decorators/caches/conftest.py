import pytest

from src.tests.unit.trainings.training_day.decorators.factories.training_day_cache_factory import (
    TrainingDayCacheFactory,
)
from src.tests.unit.trainings.training_day.decorators.fake_objects.fake_training_day_cache import (
    FakeTrainingDayCache,
)


@pytest.fixture
def training_day_cache() -> FakeTrainingDayCache:
    return FakeTrainingDayCache()


@pytest.fixture
def tr_day_cache_factory(
    training_day_cache: FakeTrainingDayCache,
) -> TrainingDayCacheFactory:
    return TrainingDayCacheFactory(training_day_cache)
