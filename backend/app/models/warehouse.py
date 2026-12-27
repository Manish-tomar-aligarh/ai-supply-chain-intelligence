from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Text,
    DateTime,
    func,
    CheckConstraint
)

from app.database import Base


class Warehouse(Base):

    __tablename__ = "warehouses"

    __table_args__ = (
        CheckConstraint(
            "capacity >= 0",
            name="check_warehouse_capacity"
        ),
        CheckConstraint(
            "used_capacity >= 0",
            name="check_warehouse_used_capacity"
        ),
        CheckConstraint(
            "used_capacity <= capacity",
            name="check_warehouse_capacity_limit"
        ),
    )

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(150),
        nullable=False,
        index=True
    )

    code = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )

    location = Column(
        String(255),
        nullable=False
    )

    capacity = Column(
        Integer,
        nullable=False,
        default=0
    )

    used_capacity = Column(
        Integer,
        nullable=False,
        default=0
    )

    description = Column(
        Text,
        nullable=True
    )

    is_active = Column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    @property
    def available_capacity(self):
        return self.capacity - self.used_capacity