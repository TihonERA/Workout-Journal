from unittest.mock import AsyncMock

import pytest

from src.tests.unit.constants import DEFAULT_USER_ID
from src.tests.unit.training_records.constants import DEFAULT_ID
from src.training_records.infrastructure.caches.repositories.cached_training_record_repository import (
    CachedTrainingRecordRepository,
)


async def test_success(
    mock_repo: AsyncMock,
    cached_repo: CachedTrainingRecordRepository,
    mock_cache: AsyncMock,
) -> None:
    mock_repo.delete.return_value = True

    result = await cached_repo.delete(user_id=DEFAULT_USER_ID, id=DEFAULT_ID)

    assert result
    mock_repo.delete.assert_awaited_once_with(user_id=DEFAULT_USER_ID, id=DEFAULT_ID)
    mock_cache.delete_training_record.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID, id=DEFAULT_ID
    )
    mock_cache.delete_user_records.assert_awaited_once_with(user_id=DEFAULT_USER_ID)


async def test_returning_false(
    mock_repo: AsyncMock,
    cached_repo: CachedTrainingRecordRepository,
    mock_cache: AsyncMock,
) -> None:
    mock_repo.delete.return_value = False

    result = await cached_repo.delete(user_id=DEFAULT_USER_ID, id=DEFAULT_ID)

    assert not result
    mock_repo.delete.assert_awaited_once_with(user_id=DEFAULT_USER_ID, id=DEFAULT_ID)
    mock_cache.delete_training_record.assert_not_awaited()
    mock_cache.delete_user_records.assert_not_awaited()


async def test_does_not_invalidate_on_error(
    mock_repo: AsyncMock,
    cached_repo: CachedTrainingRecordRepository,
    mock_cache: AsyncMock,
) -> None:
    mock_repo.delete.side_effect = RuntimeError()

    with pytest.raises(RuntimeError):
        await cached_repo.delete(user_id=DEFAULT_USER_ID, id=DEFAULT_ID)

    mock_repo.delete.assert_awaited_once_with(user_id=DEFAULT_USER_ID, id=DEFAULT_ID)
    mock_cache.delete_training_record.assert_not_awaited()
    mock_cache.delete_user_records.assert_not_awaited()
