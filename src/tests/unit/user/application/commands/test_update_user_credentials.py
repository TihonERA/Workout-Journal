from unittest.mock import AsyncMock

import pytest

from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.user.constants import (
    DEFAULT_NEW_EMAIL_TEXT,
    DEFAULT_NEW_HASHED_PASSWORD,
    DEFAULT_NEW_LOGIN,
    DEFAULT_NEW_LOGIN_TEXT,
)
from src.tests.unit.user.factories import make_user
from src.tests.unit.user.fakes.fake_user_repo import FakeUserRepo
from src.tests.unit.user.persisting_factories.persistent_user_factory import (
    PersistentUserFactory,
)
from src.user.application.commands.update_user_credentials import (
    IPasswordHasher,
    UpdateUserCredentials,
)
from src.user.application.dto import UpdateUserCredentialsCommand


@pytest.fixture
def mock_pass_hasher() -> AsyncMock:
    return AsyncMock(spec=IPasswordHasher)


@pytest.fixture
def use_case(
    fake_uow: FakeUnitOfWork, mock_pass_hasher: AsyncMock
) -> UpdateUserCredentials:
    return UpdateUserCredentials(
        unit_of_work=fake_uow, password_hasher=mock_pass_hasher
    )


async def test_success(
    pers_user_factory: PersistentUserFactory,
    mock_pass_hasher: AsyncMock,
    use_case: UpdateUserCredentials,
    user_repo: FakeUserRepo,
    fake_uow: FakeUnitOfWork,
) -> None:
    user = await pers_user_factory.create_user()
    assert user.id is not None
    mock_pass_hasher.verify_password.return_value = True
    mock_pass_hasher.hash_password.return_value = DEFAULT_NEW_HASHED_PASSWORD
    command = UpdateUserCredentialsCommand(
        id=user.id,
        login=DEFAULT_NEW_LOGIN_TEXT,
        email=DEFAULT_NEW_EMAIL_TEXT,
        password="password",
        current_password="password",
    )
    expected = make_user(
        id=user.id,
        login=DEFAULT_NEW_LOGIN_TEXT,
        email=DEFAULT_NEW_EMAIL_TEXT,
        hashed_password=DEFAULT_NEW_HASHED_PASSWORD,
    )

    await use_case(command=command)

    user = await user_repo.get_by_id(id=user.id)
    assert user == expected
    assert fake_uow.committed
