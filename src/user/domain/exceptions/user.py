from src.shared.domain.exceptions import DomainError


class InvalidPasswordError(DomainError):
    def __init__(self) -> None:
        super().__init__("Invalid password")


class InvalidLoginError(DomainError):
    def __init__(self, min_length: int, max_length: int) -> None:
        super().__init__(
            f"Login must be between {min_length} and {max_length} characters"
        )


class InvalidEmailLengthError(DomainError):
    def __init__(self, max_length: int) -> None:
        super().__init__(f"Email address must not exceed {max_length} characters")


class InvalidEmailFormatError(DomainError):
    def __init__(self) -> None:
        super().__init__("Email format is invalid")
