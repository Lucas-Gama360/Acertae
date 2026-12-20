
from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    String,
    Integer,
    DateTime,
    ForeignKey,
    Index,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.models import Base


class Attachment(Base):
    __tablename__ = "attachments"

    __table_args__ = (
        Index(
            "ix_attachments_owner",
            "owner_type",
            "owner_id"
        ),
        Index(
            "ix_attachments_trip_uploaded",
            "trip_id",
            "uploaded_at"
        ),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )

    trip_id: Mapped[UUID] = mapped_column(
        ForeignKey("trips.id"),
        nullable=False
    )

    owner_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    owner_id: Mapped[UUID] = mapped_column(
        nullable=False
    )

    file_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    stored_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    stored_path: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    mime_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    file_size: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    width: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    height: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True
    )

    uploaded_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )
