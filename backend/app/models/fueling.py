
from datetime import datetime
from decimal import Decimal
from uuid import UUID, uuid4

from sqlalchemy import (
    String,
    Text,
    Numeric,
    DateTime,
    Integer,
    ForeignKey,
    CheckConstraint,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.models import Base


class Fueling(Base):
    __tablename__ = "fuelings"

    __table_args__ = (
        CheckConstraint(
            "fuel_type IN ('diesel_comum', 'diesel_s10', 'diesel_aditivado', 'outro')",
            name="ck_fuelings_fuel_type"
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

    amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    fuel_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    liters: Mapped[Decimal | None] = mapped_column(
        Numeric(8, 3),
        nullable=True
    )
    
    station_name: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    station_city: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )

    fueled_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False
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
