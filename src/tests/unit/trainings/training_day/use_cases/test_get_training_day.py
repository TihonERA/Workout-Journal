from unittest.mock import AsyncMock

import pytest

from src.trainings.training_day.application.dto import TrainingDayReadDTO
from src.trainings.training_day.application.use_cases.get_training_day import (
    GetTrainingDayUseCase,
    TrainingDayReaderPort,
)
from src.trainings.training_day.domain.exceptions.training_day_exceptions import (
    TrainingDayNotFound,
)


@pytest.fixture
def mock_tr_day_reader() -> AsyncMock:
    return AsyncMock(spec=TrainingDayReaderPort)


@pytest.fixture
def use_case(mock_tr_day_reader: AsyncMock) -> GetTrainingDayUseCase:
    return GetTrainingDayUseCase(mock_tr_day_reader)


async def test_success(
    mock_tr_day_reader: AsyncMock, use_case: GetTrainingDayUseCase
) -> None:
    training_day = TrainingDayReadDTO(
        id=10, workout_id=1, name="Legs", day_order=1, day_exercises=[]
    )
    mock_tr_day_reader.get.return_value = training_day

    result = await use_case(day_id=training_day.id)

    assert result == training_day
    mock_tr_day_reader.get.assert_awaited_once_with(id=training_day.id)


async def test_not_found(
    mock_tr_day_reader: AsyncMock, use_case: GetTrainingDayUseCase
) -> None:
    day_id = -1

    mock_tr_day_reader.get.return_value = None

    with pytest.raises(TrainingDayNotFound):
        await use_case(day_id=day_id)

    mock_tr_day_reader.get.assert_awaited_once_with(id=day_id)
