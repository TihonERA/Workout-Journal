from typing import Protocol
from uuid import UUID

from src.shared.application.ports import IUnitOfWork
from src.training_records.application.exceptions import TrainingRecordNotFoundError
from src.training_records.domain.models.training_record import TrainingRecord


class ITrainingRecordRepositoryDeleter(Protocol):
    async def get_by_id(self, id: UUID) -> TrainingRecord | None: ...
    async def delete(self, id: UUID) -> None: ...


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
            training_record = await self._uow.tr_record_repo.get_by_id(id=id)

            if training_record is None:
                raise TrainingRecordNotFoundError(training_record_id=id)
            training_record.ensure_ownership(user_id=user_id)

            await self._uow.tr_record_repo.delete(id=id)
            await self._uow.commit()
