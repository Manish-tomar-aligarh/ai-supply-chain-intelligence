from fastapi import APIRouter, Depends, HTTPException, Query, status

from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models import Supplier

from app.schemas.supplier import (
    SupplierCreate,
    SupplierUpdate,
    SupplierResponse,
)


router = APIRouter(
    prefix="/api/suppliers",
    tags=["Suppliers"],
)


# CREATE SUPPLIER
@router.post(
    "",
    response_model=SupplierResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_supplier(
    supplier_data: SupplierCreate,
    db: Session = Depends(get_db),
):

    supplier = Supplier(**supplier_data.model_dump())

    try:

        db.add(supplier)
        db.commit()
        db.refresh(supplier)

        return supplier

    except IntegrityError:

        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A supplier with this GST number already exists.",
        )


# GET ALL SUPPLIERS WITH SEARCH AND PAGINATION
@router.get("")
def get_suppliers(
    search: str | None = Query(default=None, max_length=150),
    city: str | None = Query(default=None, max_length=100),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):

    query = select(Supplier)

    # Search by supplier name, company or email
    if search and search.strip():

        search_term = f"%{search.strip()}%"

        query = query.where(
            Supplier.supplier_name.ilike(search_term)
            | Supplier.company_name.ilike(search_term)
            | Supplier.email.ilike(search_term)
        )

    # Filter by city
    if city and city.strip():

        query = query.where(
            Supplier.city.ilike(city.strip())
        )

    # Count total suppliers
    count_query = select(func.count()).select_from(
        query.order_by(None).subquery()
    )

    total = db.scalar(count_query) or 0

    # Pagination
    offset = (page - 1) * page_size

    suppliers_query = (
        query.order_by(Supplier.id.desc())
        .offset(offset)
        .limit(page_size)
    )

    suppliers = db.scalars(suppliers_query).all()

    return {
        "items": suppliers,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": (total + page_size - 1) // page_size,
    }


# GET ONE SUPPLIER
@router.get(
    "/{supplier_id}",
    response_model=SupplierResponse,
)
def get_supplier(
    supplier_id: int,
    db: Session = Depends(get_db),
):

    supplier = db.get(Supplier, supplier_id)

    if supplier is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Supplier not found.",
        )

    return supplier


# UPDATE SUPPLIER
@router.patch(
    "/{supplier_id}",
    response_model=SupplierResponse,
)
def update_supplier(
    supplier_id: int,
    supplier_data: SupplierUpdate,
    db: Session = Depends(get_db),
):

    supplier = db.get(Supplier, supplier_id)

    if supplier is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Supplier not found.",
        )

    update_data = supplier_data.model_dump(exclude_unset=True)

    if not update_data:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Provide at least one field to update.",
        )

    for field, value in update_data.items():

        if value is None and field != "gst_number":

            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"{field} cannot be null.",
            )

    for field, value in update_data.items():

        setattr(supplier, field, value)

    try:

        db.commit()
        db.refresh(supplier)

        return supplier

    except IntegrityError:

        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Supplier update failed because of a data conflict.",
        )


# DELETE SUPPLIER
@router.delete(
    "/{supplier_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_supplier(
    supplier_id: int,
    db: Session = Depends(get_db),
):

    supplier = db.get(Supplier, supplier_id)

    if supplier is None:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Supplier not found.",
        )

    db.delete(supplier)
    db.commit()

    return None