from unittest.mock import AsyncMock

import pytest

from src.tests.unit.training_records.infrastructure.caches.readers.test_cached_training_repository.factories import (
    make_training_record,
)
from src.training_records.infrastructure.caches.repositories.cached_training_record_repository import (
    CachedTrainingRecordRepository,
)


async def test_success(
    mock_repo: AsyncMock,
    cached_repo: CachedTrainingRecordRepository,
    mock_cache: AsyncMock,
) -> None:
    tr_record = make_training_record()

    await cached_repo.create(training_record=tr_record)

    mock_repo.create.assert_awaited_once_with(training_record=tr_record)
    mock_cache.delete_training_record.assert_awaited_once_with(
        user_id=tr_record.user_id, id=tr_record.id
    )
    mock_cache.delete_user_records.assert_awaited_once_with(user_id=tr_record.user_id)


async def test_does_not_invalidate_on_error(
    mock_repo: AsyncMock,
    cached_repo: CachedTrainingRecordRepository,
    mock_cache: AsyncMock,
) -> None:
    tr_record = make_training_record()
    mock_repo.create.side_effect = RuntimeError()

    with pytest.raises(RuntimeError):
        await cached_repo.create(training_record=tr_record)

    mock_repo.create.assert_awaited_once_with(training_record=tr_record)
    mock_cache.delete_training_record.assert_not_awaited()
    mock_cache.delete_user_records.assert_not_awaited()
