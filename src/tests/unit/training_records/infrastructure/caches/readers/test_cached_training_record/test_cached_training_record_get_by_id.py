from unittest.mock import AsyncMock

from src.tests.unit.constants import DEFAULT_USER_ID
from src.tests.unit.training_records.constants import DEFAULT_ID
from src.tests.unit.training_records.infrastructure.caches.readers.test_cached_training_record.factories import (
    make_training_record_read,
)
from src.training_records.infrastructure.caches.readers.cached_training_record_reader import (
    CachedTrainingRecordReader,
)


async def test_cache_hit(
    mock_reader: AsyncMock,
    cached_reader: CachedTrainingRecordReader,
    mock_cache: AsyncMock,
) -> None:
    expected = make_training_record_read()
    mock_cache.get_by_id.return_value = expected

    result = await cached_reader.get_by_id(user_id=DEFAULT_USER_ID, id=DEFAULT_ID)

    assert result == expected
    mock_cache.get_by_id.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID, id=DEFAULT_ID
    )
    mock_reader.get_by_id.assert_not_awaited()


async def test_cache_miss(
    mock_reader: AsyncMock,
    cached_reader: CachedTrainingRecordReader,
    mock_cache: AsyncMock,
) -> None:
    expected = make_training_record_read()
    mock_cache.get_by_id.return_value = None
    mock_reader.get_by_id.return_value = expected

    result = await cached_reader.get_by_id(user_id=DEFAULT_USER_ID, id=DEFAULT_ID)

    assert result == expected
    mock_cache.get_by_id.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID, id=DEFAULT_ID
    )
    mock_reader.get_by_id.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID, id=DEFAULT_ID
    )
