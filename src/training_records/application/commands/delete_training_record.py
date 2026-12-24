from typing import Protocol
from uuid import UUID

from src.shared.application.ports import IUnitOfWork
from src.training_records.application.exceptions import TrainingRecordNotFoundError


class ITrainingRecordRepositoryDeleter(Protocol):
    async def delete(self, user_id: UUID, id: UUID) -> bool: ...


class IUnitOfWorKTrainingRecordRepositoryDeleter(IUnitOfWork, Protocol):
    @property
    def tr_record_repo(self) -> ITrainingRecordRepositoryDeleter: ...


class DeleteTrainingRecord:
    def __init__(
        self, unit_of_work: IUnitOfWorKTrainingRecordRepositoryDeleter
    ) -> None:
        self._uow = unit_of_work

    async def __call__(self, user_id: UUID, id: UUID) -> None:
        async with self._uow:
            result = await self._uow.tr_record_repo.delete(user_id=user_id, id=id)

            if not result:
                raise TrainingRecordNotFoundError(training_record_id=id)

            await self._uow.commit()
