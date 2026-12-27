from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime


class WarehouseBase(BaseModel):

    name: str = Field(
        ...,
        min_length=2,
        max_length=150
    )

    code: str = Field(
        ...,
        min_length=2,
        max_length=50
    )

    location: str = Field(
        ...,
        min_length=2,
        max_length=255
    )

    capacity: int = Field(
        ...,
        ge=0
    )

    used_capacity: int = Field(
        default=0,
        ge=0
    )

    description: Optional[str] = None

    is_active: bool = True


class WarehouseCreate(WarehouseBase):
    pass


class WarehouseUpdate(BaseModel):

    name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=150
    )

    code: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=50
    )

    location: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=255
    )

    capacity: Optional[int] = Field(
        default=None,
        ge=0
    )

    used_capacity: Optional[int] = Field(
        default=None,
        ge=0
    )

    description: Optional[str] = None

    is_active: Optional[bool] = None


class WarehouseResponse(WarehouseBase):

    id: int

    available_capacity: int

    created_at: datetime

    updated_at: Optional[datetime] = None

    model_config = ConfigDict(
        from_attributes=True
    )