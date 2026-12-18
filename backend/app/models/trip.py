
from datetime import date, datetime
from decimal import Decimal
from uuid import UUID, uuid4

from sqlalchemy import (
    String,
    Text,
    Numeric,
    Date,
    DateTime,
    Integer,
    ForeignKey,
    CheckConstraint,
    func
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import Base


class Trip(Base):
    __tablename__ = "trips"

    __table_args__ = (
        CheckConstraint(
            "status IN ('planned', 'in_progress', 'finished', 'settled', 'cancelled')",
            name="ck_trips_status"
        ),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    origin: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    destinations: Mapped[list[str]] = mapped_column(
        JSONB,
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="planned",
        nullable=False
    )

    freight_total: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    commission_pct: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        default=Decimal("12.00"),
        nullable=False
    )

    advance_pct: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        default=Decimal("45.00"),
        nullable=False
    )
    
    actual_start_at: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    actual_end_at: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    deleted_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    advance: Mapped["Advance"] = relationship(
        back_populates="trip",
        uselist=False
    )
