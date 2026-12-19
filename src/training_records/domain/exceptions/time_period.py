from src.shared.domain.exceptions import DomainError


class InvalidTimePeriodError(DomainError):
    def __init__(self) -> None:
        super().__init__("Duration of training must be between 0 and 8 hours")
