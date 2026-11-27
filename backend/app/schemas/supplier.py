from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
)


class SupplierCreate(BaseModel):

    supplier_name: str = Field(
        min_length=2,
        max_length=150,
    )

    company_name: str = Field(
        min_length=2,
        max_length=150,
    )

    email: EmailStr

    phone: str = Field(
        min_length=10,
        max_length=20,
    )

    contact_person: str = Field(
        min_length=2,
        max_length=150,
    )

    address: str = Field(
        min_length=3,
        max_length=255,
    )

    city: str = Field(
        min_length=2,
        max_length=100,
    )

    state: str = Field(
        min_length=2,
        max_length=100,
    )

    country: str = Field(
        default="India",
        min_length=2,
        max_length=100,
    )

    gst_number: str | None = Field(
        default=None,
        min_length=15,
        max_length=15,
    )

    @field_validator(
        "supplier_name",
        "company_name",
        "phone",
        "contact_person",
        "address",
        "city",
        "state",
        "country",
    )
    @classmethod
    def validate_text(cls, value: str) -> str:

        value = value.strip()

        if not value:
            raise ValueError("This field cannot be empty.")

        return value

    @field_validator("gst_number")
    @classmethod
    def validate_gst(cls, value: str | None) -> str | None:

        if value is None:
            return None

        value = value.strip().upper()

        if not value:
            return None

        if len(value) != 15:
            raise ValueError("GST number must contain 15 characters.")

        return value


class SupplierUpdate(BaseModel):

    supplier_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150,
    )

    company_name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150,
    )

    email: EmailStr | None = None

    phone: str | None = Field(
        default=None,
        min_length=10,
        max_length=20,
    )

    contact_person: str | None = Field(
        default=None,
        min_length=2,
        max_length=150,
    )

    address: str | None = Field(
        default=None,
        min_length=3,
        max_length=255,
    )

    city: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )

    state: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )

    country: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )

    gst_number: str | None = Field(
        default=None,
        min_length=15,
        max_length=15,
    )

    @field_validator(
        "supplier_name",
        "company_name",
        "phone",
        "contact_person",
        "address",
        "city",
        "state",
        "country",
    )
    @classmethod
    def validate_optional_text(
        cls,
        value: str | None,
    ) -> str | None:

        if value is None:
            return value

        value = value.strip()

        if not value:
            raise ValueError("This field cannot be empty.")

        return value

    @field_validator("gst_number")
    @classmethod
    def validate_optional_gst(
        cls,
        value: str | None,
    ) -> str | None:

        if value is None:
            return None

        value = value.strip().upper()

        if not value:
            return None

        if len(value) != 15:
            raise ValueError("GST number must contain 15 characters.")

        return value


class SupplierResponse(SupplierCreate):

    id: int

    created_at: datetime

    model_config = ConfigDict(from_attributes=True)