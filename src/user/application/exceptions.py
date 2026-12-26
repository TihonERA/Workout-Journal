from uuid import UUID

from src.shared.application.exceptions import ApplicationError


class InvalidPasswordError(ApplicationError):
    def __init__(self) -> None:
        super().__init__("Invalid password")


class UserConcurrentlyDeletedError(ApplicationError):
    def __init__(self, id: UUID) -> None:
        super().__init__(f"User with id: {id} was concurrently deleted")


class UserNotCreatedError(ApplicationError):
    def __init__(self) -> None:
        super().__init__("Cant change unexisting user")


class UserAlreadyExistsError(ApplicationError):
    def __init__(self) -> None:
        super().__init__("User with this login or email already exists")


class UserNotFoundError(ApplicationError):
    def __init__(self, id: UUID) -> None:
        super().__init__(f"Use with id: {id} was not found")
