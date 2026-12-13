from typing import Protocol

from src.shared.application.ports import IUnitOfWork
from src.trainings.application.ports.workout import IWorkoutEditor


class IUnitOfWorkWorkoutEditor(IUnitOfWork, Protocol):
    @property
    def workout_repo(self) -> IWorkoutEditor: ...
