from datetime import datetime, timezone

import pytest

from src.training_records.domain.exceptions.time_stamp import MissingTimeZoneError
from src.training_records.domain.value_objects.time_stamp import TimeStamp


def test_success() -> None:
    time = datetime(
        year=2026, month=12, day=19, hour=14, minute=45, tzinfo=timezone.utc
    )

    time_stamp = TimeStamp(value=time)

    assert time_stamp.value == time


def test_invalid_time_stamp() -> None:
    time = datetime(year=2026, month=12, day=19, hour=2, minute=46)

    with pytest.raises(MissingTimeZoneError):
        TimeStamp(value=time)
