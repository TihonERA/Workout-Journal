from src.shared.domain.exceptions import DomainError


class MissingTimeZoneError(DomainError):
    def __init__(self) -> None:
        super().__init__("Data must include timezone informsation.")
