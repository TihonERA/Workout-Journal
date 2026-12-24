from unittest.mock import AsyncMock

import pytest

from src.training_records.infrastructure.caches.repositories.cached_training_record_repository import (
    CachedTrainingRecordRepository,
)
from src.training_records.infrastructure.ports import ITrainingRecordRepository


@pytest.fixture
def mock_repo() -> AsyncMock:
    return AsyncMock(spec=ITrainingRecordRepository)


@pytest.fixture
def cached_repo(
    mock_repo: AsyncMock, mock_cache: AsyncMock
) -> CachedTrainingRecordRepository:
    return CachedTrainingRecordRepository(
        training_record_repo=mock_repo, training_record_cache=mock_cache
    )
