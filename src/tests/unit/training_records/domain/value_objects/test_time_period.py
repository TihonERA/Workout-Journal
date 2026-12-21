from datetime import datetime, timedelta

import pytest

from src.tests.unit.training_records.constants import (
    DEFAULT_FINISHED_AT,
    DEFAULT_STARTED_AT,
)
from src.training_records.domain.exceptions.time_period import InvalidTimePeriodError
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.time_stamp import TimeStamp


def test_success() -> None:
    period = TimePeriod(
        started_at=TimeStamp(DEFAULT_STARTED_AT),
        finished_at=TimeStamp(DEFAULT_FINISHED_AT),
    )

    assert period.started_at.value == DEFAULT_STARTED_AT
    assert period.finished_at.value == DEFAULT_FINISHED_AT


@pytest.mark.parametrize(
    "start, end",
    [
        pytest.param(
            DEFAULT_STARTED_AT,
            DEFAULT_STARTED_AT - timedelta(minutes=10),
            id="lower than minimum duration",
        ),
        pytest.param(
            DEFAULT_STARTED_AT,
            DEFAULT_STARTED_AT + timedelta(hours=10),
            id="higher than maximum duration",
        ),
    ],
)
def test_invalide_time_period(start: datetime, end: datetime) -> None:
    start = start
    end = end

    with pytest.raises(InvalidTimePeriodError):
        TimePeriod(started_at=TimeStamp(start), finished_at=TimeStamp(end))
