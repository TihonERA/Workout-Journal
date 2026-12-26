from pydantic import TypeAdapter

from src.user.application.dto import UserRead


class UserCacheSerializer:
    _USER_ADAPTER = TypeAdapter(UserRead)

    @classmethod
    def to_json(cls, user: UserRead) -> str:
        return cls._USER_ADAPTER.dump_json(user).decode()

    @classmethod
    def to_user(cls, json: str | bytes) -> UserRead:
        return cls._USER_ADAPTER.validate_json(json)
