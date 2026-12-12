from src.shared.domain.exceptions import DomainError


class WorkoutNotFound(DomainError):
    def __init__(self, workout_id: int | None = None) -> None:
        super().__init__(
            f"Workout with id: {workout_id or 'not created instance'} was not found"
        )


class WorkoutIdentityMissingError(DomainError):
    def __init__(self) -> None:
        super().__init__(
            "Cannot add or update training day in a workout without identity"
        )


class WorkoutAccessDenied(DomainError):
    def __init__(self) -> None:
        super().__init__("Access to this workout was denied")
