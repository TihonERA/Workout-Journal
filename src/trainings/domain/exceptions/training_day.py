from src.shared.domain.exceptions import DomainError


class TrainingDayNotFound(DomainError):
    def __init__(self, day_id: int | None = None) -> None:
        super().__init__(
            f"Day with id: {day_id or 'not_created_instance'} was not found"
        )


class TrainingDayOrderError(DomainError):
    def __init__(self, day_order: int) -> None:
        super().__init__(f"Day order must be between 1 and 7, got {day_order}")


class TrainingDayOrderConflictError(DomainError):
    def __init__(self, day_order: int) -> None:
        super().__init__(
            f"Training day with order {day_order} already exists in this workout"
        )


class TrainingDayAccessDenied(DomainError):
    def __init__(self) -> None:
        super().__init__("Access to this training_day was denied")


class TrainingDayIdentityMissingError(DomainError):
    def __init__(self) -> None:
        super().__init__(
            "Cannot add or update day exercise in a training day without identity"
        )
