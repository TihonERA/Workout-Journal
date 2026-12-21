from src.shared.domain.exceptions import DomainError


class InvalidSetNumber(DomainError):
    def __init__(self) -> None:
        super().__init__("Set number must be at least 1")
