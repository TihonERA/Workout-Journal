from datetime import datetime, timedelta, timezone

import pytest

from src.training_records.domain.exceptions.time_period import InvalidTimePeriodError
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.time_stamp import TimeStamp

DEFAULT_DATETIME = datetime(
    year=2026, month=12, day=10, hour=13, minute=10, tzinfo=timezone.utc
)


def test_success() -> None:
    end = DEFAULT_DATETIME + timedelta(minutes=10)

    period = TimePeriod(
        started_at=TimeStamp(DEFAULT_DATETIME), finished_at=TimeStamp(end)
    )

    assert period.started_at.value == DEFAULT_DATETIME
    assert period.finished_at.value == end


@pytest.mark.parametrize(
    "start, end",
    [
        pytest.param(
            DEFAULT_DATETIME,
            DEFAULT_DATETIME - timedelta(minutes=10),
            id="lower than minimum duration",
        ),
        pytest.param(
            DEFAULT_DATETIME,
            DEFAULT_DATETIME + timedelta(hours=10),
            id="higher than maximum duration",
        ),
    ],
)
def test_invalide_time_period(start: datetime, end: datetime) -> None:
    start = start
    end = end

    with pytest.raises(InvalidTimePeriodError):
        TimePeriod(started_at=TimeStamp(start), finished_at=TimeStamp(end))
