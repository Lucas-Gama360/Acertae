"""SQLAlchemy models — Fase 1 (MVP SaaS).

Todas as entidades herdam de `Base` e possuem:
- `id`: UUID (PK)
- `created_at` / `updated_at`: TIMESTAMP(timezone=True)
- `deleted_at`: TIMESTAMP(timezone=True) (soft delete)
- `user_id`: FK → users (isolamento por usuário) em todas, exceto `User` e `Subscription`
"""

from __future__ import annotations

import uuid
from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, Any

from sqlalchemy import (
    CheckConstraint,
    Date,
    DateTime,
    DECIMAL,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.dialects.postgresql import UUID, JSONB, TIMESTAMP
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

# Tipos reutilizáveis
UUIDPk = Annotated[
    uuid.UUID,
    mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        server_default=func.gen_random_uuid(),
    ),
]
CreatedAt = Annotated[
    datetime,
    mapped_column(TIMESTAMP(timezone=True), nullable=False, server_default=func.now()),
]
UpdatedAt = Annotated[
    datetime,
    mapped_column(
        TIMESTAMP(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    ),
]
DeletedAt = Annotated[
    datetime | None,
    mapped_column(TIMESTAMP(timezone=True), nullable=True),
]


class Base(DeclarativeBase):
    """Classe base para todos os modelos SQLAlchemy 2.0."""

    type_annotation_map = {
        Decimal: DECIMAL(12, 2),
    }


# ---------------------------------------------------------------------------
# User
# ---------------------------------------------------------------------------


class User(Base):
    __tablename__ = "users"

    id: Mapped[UUIDPk]
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    full_name: Mapped[str] = mapped_column(String(255), nullable=False)
    cpf: Mapped[str] = mapped_column(String(14), unique=True, nullable=False, index=True)
    phone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    avatar_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    default_commission_pct: Mapped[Decimal] = mapped_column(
        DECIMAL(5, 2), nullable=False, server_default="12.00"
    )
    default_advance_pct: Mapped[Decimal] = mapped_column(
        DECIMAL(5, 2), nullable=False, server_default="45.00"
    )
    fleet_info: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[CreatedAt]
    updated_at: Mapped[UpdatedAt]
    deleted_at: Mapped[DeletedAt]

    # Relacionamentos
    subscription: Mapped["Subscription"] = relationship(
        back_populates="user", uselist=False, cascade="all, delete-orphan"
    )
    trips: Mapped[list["Trip"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:  # pragma: no cover
        return f"<User(id={self.id}, email={self.email})>"


# ---------------------------------------------------------------------------
# Subscription
# ---------------------------------------------------------------------------


class Subscription(Base):
    __tablename__ = "subscriptions"

    id: Mapped[UUIDPk]
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
        index=True,
    )
    plan: Mapped[str] = mapped_column(
        String(20), nullable=False, server_default="basic"
    )
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, server_default="incomplete", index=True
    )
    stripe_customer_id: Mapped[str | None] = mapped_column(String(255), nullable=True)
    mercado_pago_customer_id: Mapped[str | None] = mapped_column(
        String(255), nullable=True
    )
    current_period_start: Mapped[datetime | None] = mapped_column(
        TIMESTAMP(timezone=True), nullable=True
    )
    current_period_end: Mapped[datetime | None] = mapped_column(
        TIMESTAMP(timezone=True), nullable=True
    )
    cancel_at_end_of_period: Mapped[bool] = mapped_column(
        nullable=False, server_default="false"
    )
    created_at: Mapped[CreatedAt]
    updated_at: Mapped[UpdatedAt]
    deleted_at: Mapped[DeletedAt]

    # Relacionamentos
    user: Mapped["User"] = relationship(back_populates="subscription")

    __table_args__ = (
        CheckConstraint(
            "plan IN ('basic', 'premium')",
            name="chk_subscription_plan",
        ),
        CheckConstraint(
            "status IN ('incomplete', 'trialing', 'active', 'past_due', 'canceled')",
            name="chk_subscription_status",
        ),
    )

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Subscription(id={self.id}, user_id={self.user_id}, plan={self.plan}, status={self.status})>"


# ---------------------------------------------------------------------------
# Trip
# ---------------------------------------------------------------------------


class Trip(Base):
    __tablename__ = "trips"

    id: Mapped[UUIDPk]
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    origin: Mapped[str] = mapped_column(String(255), nullable=False)
    destinations: Mapped[list[str]] = mapped_column(JSONB, nullable=False)
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, server_default="planned", index=True
    )
    freight_total: Mapped[Decimal] = mapped_column(DECIMAL(12, 2), nullable=False)
    commission_pct: Mapped[Decimal] = mapped_column(
        DECIMAL(5, 2), nullable=False, server_default="12.00"
    )
    advance_pct: Mapped[Decimal] = mapped_column(
        DECIMAL(5, 2), nullable=False, server_default="45.00"
    )
    planned_start_at: Mapped[date | None] = mapped_column(Date, nullable=True)
    actual_start_at: Mapped[date | None] = mapped_column(Date, nullable=True)
    start_odometer: Mapped[int | None] = mapped_column(Integer, nullable=True)
    actual_end_at: Mapped[date | None] = mapped_column(Date, nullable=True)
    end_odometer: Mapped[int | None] = mapped_column(Integer, nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[CreatedAt]
    updated_at: Mapped[UpdatedAt]
    deleted_at: Mapped[DeletedAt]

    # Relacionamentos
    user: Mapped["User"] = relationship(back_populates="trips")
    advances: Mapped[list["Advance"]] = relationship(
        back_populates="trip", cascade="all, delete-orphan"
    )
    fuelings: Mapped[list["Fueling"]] = relationship(
        back_populates="trip", cascade="all, delete-orphan"
    )
    expenses: Mapped[list["Expense"]] = relationship(
        back_populates="trip", cascade="all, delete-orphan"
    )
    attachments: Mapped[list["Attachment"]] = relationship(
        back_populates="trip", cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint(
            "status IN ('planned', 'in_progress', 'finished', 'settled', 'cancelled')",
            name="chk_trip_status",
        ),
        Index("ix_trip_user_status_created", "user_id", "status", "created_at"),
        Index("ix_trip_user_planned_start", "user_id", "planned_start_at"),
    )

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Trip(id={self.id}, user_id={self.user_id}, status={self.status})>"


# ---------------------------------------------------------------------------
# Advance
# ---------------------------------------------------------------------------


class Advance(Base):
    __tablename__ = "advances"

    id: Mapped[UUIDPk]
    trip_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("trips.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    amount: Mapped[Decimal] = mapped_column(DECIMAL(12, 2), nullable=False)
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)
    received_at: Mapped[datetime] = mapped_column(TIMESTAMP(timezone=True), nullable=False)
    source: Mapped[str | None] = mapped_column(String(50), nullable=True)
    created_at: Mapped[CreatedAt]
    updated_at: Mapped[UpdatedAt]
    deleted_at: Mapped[DeletedAt]

    # Relacionamentos
    trip: Mapped["Trip"] = relationship(back_populates="advances")
    attachments: Mapped[list["Attachment"]] = relationship(
        back_populates="owner", cascade="all, delete-orphan"
    )

    __table_args__ = (
        Index("ix_advance_trip_received", "trip_id", "received_at"),
    )

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Advance(id={self.id}, trip_id={self.trip_id}, amount={self.amount})>"


# ---------------------------------------------------------------------------
# Fueling
# ---------------------------------------------------------------------------


class Fueling(Base):
    __tablename__ = "fuelings"

    id: Mapped[UUIDPk]
    trip_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("trips.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    amount: Mapped[Decimal] = mapped_column(DECIMAL(12, 2), nullable=False)
    fuel_type: Mapped[str] = mapped_column(String(20), nullable=False)
    liters: Mapped[Decimal | None] = mapped_column(DECIMAL(8, 3), nullable=True)
    odometer: Mapped[int | None] = mapped_column(Integer, nullable=True)
    station_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    station_city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    fueled_at: Mapped[datetime] = mapped_column(TIMESTAMP(timezone=True), nullable=False)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[CreatedAt]
    updated_at: Mapped[UpdatedAt]
    deleted_at: Mapped[DeletedAt]

    # Relacionamentos
    trip: Mapped["Trip"] = relationship(back_populates="fuelings")
    attachments: Mapped[list["Attachment"]] = relationship(
        back_populates="owner", cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint(
            "fuel_type IN ('diesel_comum', 'diesel_s10', 'diesel_aditivado', 'outro')",
            name="chk_fueling_fuel_type",
        ),
        Index("ix_fueling_trip_fueled", "trip_id", "fueled_at"),
        Index("ix_fueling_trip_odometer", "trip_id", "odometer"),
    )

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Fueling(id={self.id}, trip_id={self.trip_id}, amount={self.amount})>"


# ---------------------------------------------------------------------------
# Expense
# ---------------------------------------------------------------------------


class Expense(Base):
    __tablename__ = "expenses"

    id: Mapped[UUIDPk]
    trip_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("trips.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    category: Mapped[str] = mapped_column(String(20), nullable=False)
    amount: Mapped[Decimal] = mapped_column(DECIMAL(12, 2), nullable=False)
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)
    expense_at: Mapped[datetime] = mapped_column(TIMESTAMP(timezone=True), nullable=False)
    city: Mapped[str | None] = mapped_column(String(100), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[CreatedAt]
    updated_at: Mapped[UpdatedAt]
    deleted_at: Mapped[DeletedAt]

    # Relacionamentos
    trip: Mapped["Trip"] = relationship(back_populates="expenses")
    attachments: Mapped[list["Attachment"]] = relationship(
        back_populates="owner", cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint(
            "category IN ('toll', 'meal', 'lodging', 'maintenance', 'documents', 'other')",
            name="chk_expense_category",
        ),
        Index("ix_expense_trip_expense_at", "trip_id", "expense_at"),
        Index("ix_expense_trip_category", "trip_id", "category"),
    )

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Expense(id={self.id}, trip_id={self.trip_id}, category={self.category})>"


# ---------------------------------------------------------------------------
# Attachment
# ---------------------------------------------------------------------------


class Attachment(Base):
    __tablename__ = "attachments"

    id: Mapped[UUIDPk]
    trip_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("trips.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    owner_type: Mapped[str] = mapped_column(String(20), nullable=False)
    owner_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), nullable=False, index=True
    )
    file_name: Mapped[str] = mapped_column(String(255), nullable=False)
    stored_name: Mapped[str] = mapped_column(String(255), nullable=False)
    stored_path: Mapped[str] = mapped_column(String(500), nullable=False)
    mime_type: Mapped[str] = mapped_column(String(100), nullable=False)
    file_size: Mapped[int] = mapped_column(Integer, nullable=False)
    width: Mapped[int | None] = mapped_column(Integer, nullable=True)
    height: Mapped[int | None] = mapped_column(Integer, nullable=True)
    uploaded_at: Mapped[CreatedAt]
    deleted_at: Mapped[DeletedAt]

    # Relacionamentos
    trip: Mapped["Trip"] = relationship(back_populates="attachments")
    owner: Mapped["Advance | Fueling | Expense"] = relationship(
        back_populates="attachments"
    )

    __table_args__ = (
        CheckConstraint(
            "owner_type IN ('advance', 'fueling', 'expense', 'trip')",
            name="chk_attachment_owner_type",
        ),
        Index("ix_attachment_owner_type_owner_id", "owner_type", "owner_id"),
        Index("ix_attachment_trip_uploaded", "trip_id", "uploaded_at"),
    )

    def __repr__(self) -> str:  # pragma: no cover
        return f"<Attachment(id={self.id}, trip_id={self.trip_id}, owner_type={self.owner_type})>"
