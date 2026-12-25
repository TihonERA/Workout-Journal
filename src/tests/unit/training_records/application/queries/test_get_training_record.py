from unittest.mock import AsyncMock

import pytest

from src.tests.unit.constants import DEFAULT_TITLE
from src.tests.unit.training_records.constants import (
    DEFAULT_ID,
    DEFAULT_TIME_PERIOD,
    DEFAULT_USER_ID,
)
from src.tests.unit.training_records.factories import make_performed_exercise
from src.training_records.application.exceptions import TrainingRecordNotFoundError
from src.training_records.application.queries.get_training_record import (
    GetTrainingRecord,
    ITrainingRecordReader,
)
from src.training_records.domain.models.training_record import TrainingRecord


@pytest.fixture()
def mock_reader() -> AsyncMock:
    return AsyncMock(spec=ITrainingRecordReader)


@pytest.fixture()
def use_case(mock_reader: AsyncMock) -> GetTrainingRecord:
    return GetTrainingRecord(reader=mock_reader)


async def test_success(mock_reader: AsyncMock, use_case: GetTrainingRecord) -> None:
    expected = TrainingRecord.create_standalone(
        id=DEFAULT_ID,
        user_id=DEFAULT_USER_ID,
        name=DEFAULT_TITLE,
        period=DEFAULT_TIME_PERIOD,
        performed_exercises=[make_performed_exercise()],
    )
    mock_reader.get_by_id.return_value = expected

    result = await use_case(user_id=DEFAULT_USER_ID, id=DEFAULT_ID)

    assert result == expected
    mock_reader.get_by_id.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID, id=DEFAULT_ID
    )


async def test_not_found(mock_reader: AsyncMock, use_case: GetTrainingRecord) -> None:
    mock_reader.get_by_id.return_value = None

    with pytest.raises(TrainingRecordNotFoundError):
        await use_case(user_id=DEFAULT_USER_ID, id=DEFAULT_ID)

    mock_reader.get_by_id.assert_awaited_once_with(
        user_id=DEFAULT_USER_ID, id=DEFAULT_ID
    )
