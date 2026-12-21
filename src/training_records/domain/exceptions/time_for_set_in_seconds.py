from src.shared.domain.exceptions import DomainError


class InvalidTimeForSetInSeconds(DomainError):
    def __init__(self) -> None:
        super().__init__("Time for set cant be negative")
