from unittest.mock import AsyncMock

import pytest

from src.tests.unit.constants import DEFAULT_NAME_TEXT, DEFAULT_USER_ID
from src.tests.unit.user.constants import DEFAULT_EMAIL_TEXT, DEFAULT_LOGIN_TEXT
from src.user.application.dto import UserRead
from src.user.application.exceptions import UserNotFoundError
from src.user.application.queries.get_user import GetUser, IUserReader


@pytest.fixture
def mock_reader() -> AsyncMock:
    return AsyncMock(spec=IUserReader)


@pytest.fixture
def use_case(mock_reader: AsyncMock) -> GetUser:
    return GetUser(user_reader=mock_reader)


async def test_success(mock_reader: AsyncMock, use_case: GetUser) -> None:
    expected = UserRead(
        id=DEFAULT_USER_ID,
        name=DEFAULT_NAME_TEXT,
        login=DEFAULT_LOGIN_TEXT,
        email=DEFAULT_EMAIL_TEXT,
    )
    mock_reader.get_by_id.return_value = expected

    result = await use_case(id=DEFAULT_USER_ID)

    assert result == expected
    mock_reader.get_by_id.assert_awaited_once_with(id=DEFAULT_USER_ID)


async def test_not_found(mock_reader: AsyncMock, use_case: GetUser) -> None:
    mock_reader.get_by_id.return_value = None

    with pytest.raises(UserNotFoundError):
        await use_case(id=DEFAULT_USER_ID)

    mock_reader.get_by_id.assert_awaited_once_with(id=DEFAULT_USER_ID)
