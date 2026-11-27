from datetime import datetime

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Supplier(Base):
    __tablename__ = "suppliers"

    # Supplier ID
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    # Supplier Name
    supplier_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    # Company Name
    company_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    # Email
    email: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    # Phone
    phone: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    # Contact Person
    contact_person: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )

    # Address
    address: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    # City
    city: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    # State
    state: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    # Country
    country: Mapped[str] = mapped_column(
        String(100),
        default="India",
        nullable=False,
    )

    # GST Number
    gst_number: Mapped[str | None] = mapped_column(
        String(15),
        unique=True,
        nullable=True,
    )

    # Created Date
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )