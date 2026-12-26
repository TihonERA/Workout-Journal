from src.shared.domain.value_objects.entity_title import EntityTitle
from src.user.domain.models.user import User
from src.user.domain.value_objects.email import Email
from src.user.domain.value_objects.login import Login
from src.user.infrastructure.models.user import UserModel


class UserMapper:
    @staticmethod
    def to_domain(user_model: UserModel) -> User:
        return User(
            id=user_model.id,
            name=EntityTitle(value=user_model.name),
            login=Login(value=user_model.login),
            email=Email(value=user_model.email),
            hashed_password=user_model.hash_password,
        )

    @staticmethod
    def to_orm(user: User) -> UserModel:
        return UserModel(
            id=user.id,
            name=user.name.value,
            login=user.name.value,
            email=user.email.value,
            hashed_password=user.hashed_password,
        )
