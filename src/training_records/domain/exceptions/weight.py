from src.shared.domain.exceptions import DomainError


class InvalidWeightError(DomainError):
    def __init__(self) -> None:
        super().__init__("Weight cant be negative")
