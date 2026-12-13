from src.shared.domain.exceptions import DomainError


class WorkoutIdentityMissingError(DomainError):
    def __init__(self) -> None:
        super().__init__(
            "Cannot add or update training day in a workout without identity"
        )


class WorkoutAccessDenied(DomainError):
    def __init__(self) -> None:
        super().__init__("Access to this workout was denied")
