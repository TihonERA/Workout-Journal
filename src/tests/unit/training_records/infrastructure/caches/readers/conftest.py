from unittest.mock import AsyncMock

import pytest

from src.training_records.infrastructure.caches.ports import ITrainingRecordCache


@pytest.fixture
def mock_cache() -> AsyncMock:
    return AsyncMock(spec=ITrainingRecordCache)
