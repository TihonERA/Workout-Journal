from unittest.mock import AsyncMock

import pytest

from src.tests.unit.training_records.constants import (
    DEFAULT_USER_ID,
)
from src.tests.unit.training_records.infrastructure.caches.readers.test_cached_training_record.constants import (
    DEFAULT_CREATED_FROM,
    DEFAULT_CREATED_TO,
    DEFAULT_DAY_ID,
    DEFAULT_PAGE,
    DEFAULT_WORKOUT_ID,
)
from src.tests.unit.training_records.infrastructure.caches.readers.test_cached_training_record.factories import (
    make_training_record_read,
)
from src.training_records.application.dto import TrainingRecordRead
from src.training_records.infrastructure.caches.readers.cached_training_record_reader import (
    CachedTrainingRecordReader,
)


@pytest.mark.parametrize(
    "expected",
    [
        pytest.param(
            [make_training_record_read() for _ in range(10)], id="Not empty return list"
        ),
        pytest.param([], id="Empty return list"),
    ],
)
async def test_cache_hit(
    mock_reader: AsyncMock,
    cached_reader: CachedTrainingRecordReader,
    mock_cache: AsyncMock,
    expected: list[TrainingRecordRead],
) -> None:
    mock_cache.get_training_records.return_value = expected

    result = await cached_reader.get_training_records(
        user_id=DEFAULT_USER_ID,
        workout_id=DEFAULT_WORKOUT_ID,
        day_id=DEFAULT_DAY_ID,
        created_from=DEFAULT_CREATED_FROM,
        created_to=DEFAULT_CREATED_TO,
        page=DEFAULT_PAGE,
    )

    assert result == expected
    mock_cache.get_training_records.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID,
        workout_id=DEFAULT_WORKOUT_ID,
        day_id=DEFAULT_DAY_ID,
        created_from=DEFAULT_CREATED_FROM,
        created_to=DEFAULT_CREATED_TO,
        page=DEFAULT_PAGE,
    )
    mock_reader.get_training_records.assert_not_awaited()


@pytest.mark.parametrize(
    "expected",
    [
        pytest.param(
            [make_training_record_read() for _ in range(10)], id="Not empty return list"
        ),
        pytest.param([], id="Empty return list"),
    ],
)
async def test_cache_miss(
    mock_reader: AsyncMock,
    cached_reader: CachedTrainingRecordReader,
    mock_cache: AsyncMock,
    expected: list[TrainingRecordRead],
) -> None:
    mock_cache.get_training_records.return_value = None
    mock_reader.get_training_records.return_value = expected

    result = await cached_reader.get_training_records(
        user_id=DEFAULT_USER_ID,
        workout_id=DEFAULT_WORKOUT_ID,
        day_id=DEFAULT_DAY_ID,
        created_from=DEFAULT_CREATED_FROM,
        created_to=DEFAULT_CREATED_TO,
        page=DEFAULT_PAGE,
    )
    assert result == expected
    mock_cache.get_training_records.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID,
        workout_id=DEFAULT_WORKOUT_ID,
        day_id=DEFAULT_DAY_ID,
        created_from=DEFAULT_CREATED_FROM,
        created_to=DEFAULT_CREATED_TO,
        page=DEFAULT_PAGE,
    )
    mock_reader.get_training_records.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID,
        workout_id=DEFAULT_WORKOUT_ID,
        day_id=DEFAULT_DAY_ID,
        created_from=DEFAULT_CREATED_FROM,
        created_to=DEFAULT_CREATED_TO,
        page=DEFAULT_PAGE,
    )
