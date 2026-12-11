from src.shared.application.exceptions import ApplicationError


class TrainingDayNotCreatedError(ApplicationError):
    def __init__(self) -> None:
        super().__init__("Cant change unexisting training day")


class TrainingDayConcurrencyError(ApplicationError):
    def __init__(self, id: int) -> None:
        super().__init__(
            f"Training Day with id: {id} was concurrently deleted or does not exist"
        )


class TrainingDayUniqueConstraintError(ApplicationError): ...


class TrainingDayOrderConflictError(ApplicationError):
    def __init__(self, day_order: int) -> None:
        super().__init__(
            f"Training day with order {day_order} already exists in this workout"
        )
