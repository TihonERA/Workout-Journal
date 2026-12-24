from unittest.mock import AsyncMock

from src.tests.unit.training_records.infrastructure.caches.readers.test_cached_training_record.factories import (
    make_training_record_read,
)
from src.training_records.infrastructure.caches.readers.cached_training_record_reader import (
    CachedTrainingRecordReader,
)


def test_cache_hit(
    mock_reader: AsyncMock,
    cached_reader: CachedTrainingRecordReader,
    mock_cache: AsyncMock,
) -> None:
    expected = [make_training_record_read()]
