from src.shared.domain.exceptions import DomainError


class InvalidTimePeriodError(DomainError):
    def __init__(self) -> None:
        super().__init__("Start time cant be later than finish time")
