from src.shared.domain.exceptions import DomainError


class InvalidRepsError(DomainError):
    def __init__(self) -> None:
        super().__init__("Count of reps must be at least 1")
