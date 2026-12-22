from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.shared.infrastructure.base import Base

if TYPE_CHECKING:
    from src.training_records.infrastructure.models.exercise_record import (
        ExerciseRecordModel,
    )


class TrainingRecordModel(Base):
    __tablename__ = "training_record"

    id: Mapped[UUID] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[UUID] = mapped_column(
        ForeignKey("user.id", ondelete="CASCADE"), index=True
    )
    workout_id: Mapped[int | None] = mapped_column(
        ForeignKey("workout.id", ondelete="SET NULL"), index=True
    )
    day_id: Mapped[int | None] = mapped_column(
        ForeignKey("trainingday.id", ondelete="SET NULL"), index=True
    )
    name: Mapped[str] = mapped_column(String(100))
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    finished_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    exercise_records: Mapped[list[ExerciseRecordModel]] = relationship(
        back_populates="training_record", cascade="all, delete-orphan"
    )
