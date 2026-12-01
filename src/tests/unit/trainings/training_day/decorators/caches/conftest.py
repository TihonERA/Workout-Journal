import pytest

from src.tests.unit.trainings.training_day.decorators.fake_objects.fake_training_day_cache import (
    FakeTrainingDayCache,
)


@pytest.fixture
def training_day_cache() -> FakeTrainingDayCache:
    return FakeTrainingDayCache()
