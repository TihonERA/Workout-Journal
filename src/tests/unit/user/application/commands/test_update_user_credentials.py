from unittest.mock import AsyncMock

import pytest

from src.tests.unit.constants import DEFAULT_USER_ID
from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.user.constants import (
    DEFAULT_NEW_EMAIL_TEXT,
    DEFAULT_NEW_HASHED_PASSWORD,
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
from src.user.application.exceptions import (
    InvalidPasswordError,
    UserAlreadyExistsError,
    UserConcurrentlyDeletedError,
)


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


DEFAULT_NEW_PASSWORD = "new_password"
DEFAULT_PASSWORD = "password"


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


async def test_invalid_password(
    pers_user_factory: PersistentUserFactory,
    mock_pass_hasher: AsyncMock,
    use_case: UpdateUserCredentials,
    user_repo: FakeUserRepo,
    fake_uow: FakeUnitOfWork,
) -> None:
    user = await pers_user_factory.create_user()
    assert user.id is not None
    mock_pass_hasher.verify_password.return_value = False
    command = UpdateUserCredentialsCommand(
        id=user.id,
        login=DEFAULT_NEW_LOGIN_TEXT,
        email=DEFAULT_NEW_EMAIL_TEXT,
        password=DEFAULT_NEW_PASSWORD,
        current_password=DEFAULT_NEW_PASSWORD,
    )
    expected = make_user(id=user.id)

    with pytest.raises(InvalidPasswordError):
        await use_case(command=command)

    user = await user_repo.get_by_id(id=user.id)
    assert user == expected
    assert not fake_uow.committed


@pytest.mark.parametrize(
    "initial_values, update_values",
    [
        pytest.param(
            {"login": "cool_workout"},
            {"login": "already_existing_login"},
            id="Login uniqueness",
        ),
        pytest.param(
            {"email": "cooool_email@mail.com"},
            {"email": "already_existing_email@mail.com"},
            id="Email uniqueness",
        ),
    ],
)
async def test_field_uniqueness(
    pers_user_factory: PersistentUserFactory,
    mock_pass_hasher: AsyncMock,
    use_case: UpdateUserCredentials,
    user_repo: FakeUserRepo,
    fake_uow: FakeUnitOfWork,
    initial_values: dict,
    update_values: dict,
) -> None:
    user_for_update = await pers_user_factory.create_user(**initial_values)
    await pers_user_factory.create_user(
        **update_values
    )  # создание пользователя, который уже имеет значения, которые мы хотим присвоить другому пользователю
    assert user_for_update.id is not None
    mock_pass_hasher.verify_password.return_value = True
    command = UpdateUserCredentialsCommand(
        id=user_for_update.id, current_password=DEFAULT_PASSWORD, **update_values
    )
    expected = make_user(id=user_for_update.id, **initial_values)

    with pytest.raises(UserAlreadyExistsError):
        await use_case(command=command)

    user = await user_repo.get_by_id(id=user_for_update.id)
    assert user == expected
    assert not fake_uow.committed


async def test_concurrently_deleted(use_case: UpdateUserCredentials) -> None:
    command = UpdateUserCredentialsCommand(
        id=DEFAULT_USER_ID, current_password=DEFAULT_PASSWORD
    )
    with pytest.raises(UserConcurrentlyDeletedError):
        await use_case(command=command)
