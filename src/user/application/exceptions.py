from src.shared.application.exceptions import ApplicationError


class InvalidPasswordError(ApplicationError):
    def __init__(self) -> None:
        super().__init__("Invalid password")


class UserAlreadyExistsError(ApplicationError):
    def __init__(self) -> None:
        super().__init__("User with this login or email already exists")
