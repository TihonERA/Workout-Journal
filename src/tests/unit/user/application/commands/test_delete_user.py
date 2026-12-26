from unittest.mock import Mock

import pytest

from src.tests.unit.constants import DEFAULT_USER_ID
from src.tests.unit.fakes.fake_unit_of_work import FakeUnitOfWork
from src.tests.unit.user.constants import DEFAULT_HASHED_PASSWORD, DEFAULT_PASSWORD
from src.tests.unit.user.fakes.fake_user_repo import FakeUserRepo
from src.tests.unit.user.persisting_factories.persistent_user_factory import (
    PersistentUserFactory,
)
from src.user.application.commands.delete_user import DeleteUser
from src.user.application.exceptions import (
    InvalidPasswordError,
    UserConcurrentlyDeletedError,
)
from src.user.application.ports import IPasswordVerifier


@pytest.fixture
def mock_pass_verifier() -> Mock:
    return Mock(spec=IPasswordVerifier)


@pytest.fixture
def use_case(fake_uow: FakeUnitOfWork, mock_pass_verifier: Mock) -> DeleteUser:
    return DeleteUser(unit_of_work=fake_uow, password_hasher=mock_pass_verifier)


async def test_success(
    pers_user_factory: PersistentUserFactory,
    mock_pass_verifier: Mock,
    use_case: DeleteUser,
    user_repo: FakeUserRepo,
    fake_uow: FakeUnitOfWork,
) -> None:
    user = await pers_user_factory.create_user()
    assert user.id is not None
    mock_pass_verifier.verify_password.return_value = True

    await use_case(id=user.id, current_password=DEFAULT_PASSWORD)

    assert await user_repo.get_by_id(id=user.id) is None
    assert fake_uow.committed
    mock_pass_verifier.verify_password.assert_called_once_with(
        password=DEFAULT_PASSWORD,
        hashed_password=DEFAULT_HASHED_PASSWORD,
    )


async def test_invalid_password(
    pers_user_factory: PersistentUserFactory,
    mock_pass_verifier: Mock,
    use_case: DeleteUser,
    user_repo: FakeUserRepo,
    fake_uow: FakeUnitOfWork,
) -> None:
    user = await pers_user_factory.create_user()
    assert user.id is not None
    mock_pass_verifier.verify_password.return_value = False
    wrong_password = "wrong_password"

    with pytest.raises(InvalidPasswordError):
        await use_case(id=user.id, current_password=wrong_password)

    assert await user_repo.get_by_id(id=user.id) == user
    assert not fake_uow.committed
    mock_pass_verifier.verify_password.assert_called_once_with(
        password=wrong_password,
        hashed_password=DEFAULT_HASHED_PASSWORD,
    )


async def test_concurrently_deleted(
    mock_pass_verifier: Mock,
    use_case: DeleteUser,
    fake_uow: FakeUnitOfWork,
) -> None:
    with pytest.raises(UserConcurrentlyDeletedError):
        await use_case(id=DEFAULT_USER_ID, current_password=DEFAULT_PASSWORD)

    assert not fake_uow.committed
    mock_pass_verifier.verify_password.assert_not_called()
