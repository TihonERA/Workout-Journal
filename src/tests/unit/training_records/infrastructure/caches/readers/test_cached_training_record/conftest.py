from unittest.mock import AsyncMock

import pytest

from src.training_records.infrastructure.caches.ports import ITrainingRecordCache
from src.training_records.infrastructure.caches.readers.cached_training_record_reader import (
    CachedTrainingRecordReader,
)
from src.training_records.infrastructure.ports import ITrainingRecordReader


@pytest.fixture
def mock_reader() -> AsyncMock:
    return AsyncMock(spec=ITrainingRecordReader)


@pytest.fixture
def mock_cache() -> AsyncMock:
    return AsyncMock(spec=ITrainingRecordCache)


@pytest.fixture
def cached_reader(
    mock_reader: AsyncMock, mock_cache: AsyncMock
) -> CachedTrainingRecordReader:
    return CachedTrainingRecordReader(
        training_record_reader=mock_reader, training_record_cache=mock_cache
    )
