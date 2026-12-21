from src.shared.domain.exceptions import DomainError


class SetNumberUniquenessError(DomainError):
    def __init__(self, set_number: int) -> None:
        super().__init__(f"Set with number {set_number} already submitted")
