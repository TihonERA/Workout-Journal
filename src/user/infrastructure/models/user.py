from uuid import UUID, uuid4

from sqlalchemy import String, text
from sqlalchemy.orm import Mapped, mapped_column

from src.shared.infrastructure.base import Base


class UserModel(Base):
    __tablename__ = "user"

    id: Mapped[UUID] = mapped_column(
        primary_key=True, default=uuid4, server_default=text("gen_random_uuid()")
    )
    name: Mapped[str] = mapped_column(String(100))
    login: Mapped[str] = mapped_column(String(32), index=True, unique=True)
    email: Mapped[str] = mapped_column(String(254), unique=True)
    hash_password: Mapped[str] = mapped_column()
    is_active: Mapped[bool] = mapped_column(default=True)
