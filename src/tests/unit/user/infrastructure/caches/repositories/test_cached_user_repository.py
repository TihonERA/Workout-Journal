from unittest.mock import AsyncMock

import pytest

from src.tests.unit.constants import DEFAULT_USER_ID
from src.tests.unit.user.factories import make_user
from src.user.infrastructure.caches.repositories.cached_user_repository import (
    CachedUserRepo,
    IUserCacheDeletor,
)
from src.user.infrastructure.ports import IUserRepo


@pytest.fixture
def mock_repo() -> AsyncMock:
    return AsyncMock(spec=IUserRepo)


@pytest.fixture
def mock_cache() -> AsyncMock:
    return AsyncMock(spec=IUserCacheDeletor)


@pytest.fixture
def cached_repo(mock_repo: AsyncMock, mock_cache: AsyncMock) -> CachedUserRepo:
    return CachedUserRepo(user_repo=mock_repo, user_cache=mock_cache)


async def test_get_by_id(
    mock_repo: AsyncMock, cached_repo: CachedUserRepo, mock_cache: AsyncMock
) -> None:
    user = make_user(id=DEFAULT_USER_ID)
    mock_repo.get_by_id.return_value = user

    result = await cached_repo.get_by_id(id=DEFAULT_USER_ID)

    assert result == user
    mock_repo.get_by_id.assert_awaited_once_with(id=DEFAULT_USER_ID)
    mock_cache.delete_user.assert_not_awaited()


async def test_create(
    mock_repo: AsyncMock, cached_repo: CachedUserRepo, mock_cache: AsyncMock
) -> None:
    user = make_user()
    created_user = make_user(id=DEFAULT_USER_ID)
    mock_repo.create.return_value = created_user

    result = await cached_repo.create(user=user)

    assert result == created_user
    mock_repo.create.assert_awaited_once_with(user=user)
    mock_cache.delete_user.assert_not_awaited()


async def test_save_success(
    mock_repo: AsyncMock, cached_repo: CachedUserRepo, mock_cache: AsyncMock
) -> None:
    user = make_user(id=DEFAULT_USER_ID)

    await cached_repo.save(user=user)

    mock_repo.save.assert_awaited_once_with(user=user)
    mock_cache.delete_user.assert_awaited_once_with(id=DEFAULT_USER_ID)


async def test_save_without_id_does_not_invalidate_cache(
    mock_repo: AsyncMock, cached_repo: CachedUserRepo, mock_cache: AsyncMock
) -> None:
    user = make_user()

    await cached_repo.save(user=user)

    mock_repo.save.assert_awaited_once_with(user=user)
    mock_cache.delete_user.assert_not_awaited()


async def test_save_not_invalidate_on_error(
    mock_repo: AsyncMock, cached_repo: CachedUserRepo, mock_cache: AsyncMock
) -> None:
    user = make_user(id=DEFAULT_USER_ID)
    mock_repo.save.side_effect = RuntimeError()

    with pytest.raises(RuntimeError):
        await cached_repo.save(user=user)

    mock_repo.save.assert_awaited_once_with(user=user)
    mock_cache.delete_user.assert_not_awaited()


async def test_delete_success(
    mock_repo: AsyncMock, cached_repo: CachedUserRepo, mock_cache: AsyncMock
) -> None:
    await cached_repo.delete(id=DEFAULT_USER_ID)

    mock_repo.delete.assert_awaited_once_with(id=DEFAULT_USER_ID)
    mock_cache.delete_user.assert_awaited_once_with(id=DEFAULT_USER_ID)


async def test_delete_not_invalidate_on_error(
    mock_repo: AsyncMock, cached_repo: CachedUserRepo, mock_cache: AsyncMock
) -> None:
    mock_repo.delete.side_effect = RuntimeError()

    with pytest.raises(RuntimeError):
        await cached_repo.delete(id=DEFAULT_USER_ID)

    mock_repo.delete.assert_awaited_once_with(id=DEFAULT_USER_ID)
    mock_cache.delete_user.assert_not_awaited()
