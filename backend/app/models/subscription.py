
from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    String,
    DateTime,
    Boolean,
    ForeignKey,
    CheckConstraint,
    func,
    text
)
from sqlalchemy.orm import Mapped, mapped_column

from app.models import Base


class Subscription(Base):
    __tablename__ = "subscriptions"

    __table_args__ = (
        CheckConstraint(
            "plan IN ('basic', 'premium')",
            name="ck_subscriptions_plan"
        ),
        CheckConstraint(
            "status IN ('incomplete', 'active', 'past_due', 'canceled')",
            name="ck_subscriptions_status"
        ),
    )

    id: Mapped[UUID] = mapped_column(
        primary_key=True,
        default=uuid4
    )

    user_id: Mapped[UUID] = mapped_column(
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    plan: Mapped[str] = mapped_column(
        String(20),
        default="basic",
        server_default=text("'basic'"),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="incomplete",
        server_default=text("'incomplete'"),
        nullable=False
    )

    mercadopago_customer_id: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    current_period_start: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    current_period_end: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True
    )

    cancel_at_end_of_period: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        server_default=text("false"),
        nullable=False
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
