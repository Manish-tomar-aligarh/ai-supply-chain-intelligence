from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.dependencies import get_db

from app.models.warehouse import Warehouse

from app.schemas.warehouse import (
    WarehouseCreate,
    WarehouseUpdate,
    WarehouseResponse
)


router = APIRouter(
    prefix="/api/warehouses",
    tags=["Warehouses"]
)


# CREATE WAREHOUSE

@router.post(
    "",
    response_model=WarehouseResponse,
    status_code=201
)
def create_warehouse(
    warehouse: WarehouseCreate,
    db: Session = Depends(get_db)
):

    existing = db.query(Warehouse).filter(
        Warehouse.code == warehouse.code
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Warehouse code already exists"
        )

    if warehouse.used_capacity > warehouse.capacity:
        raise HTTPException(
            status_code=400,
            detail="Used capacity cannot exceed total capacity"
        )

    new_warehouse = Warehouse(
        **warehouse.model_dump()
    )

    db.add(new_warehouse)

    db.commit()

    db.refresh(new_warehouse)

    return new_warehouse


# GET ALL WAREHOUSES

@router.get(
    "",
    response_model=list[WarehouseResponse]
)
def get_warehouses(
    search: str = Query(default=None),
    is_active: bool = Query(default=None),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):

    query = db.query(Warehouse)

    if search:
        query = query.filter(
            or_(
                Warehouse.name.ilike(f"%{search}%"),
                Warehouse.code.ilike(f"%{search}%"),
                Warehouse.location.ilike(f"%{search}%")
            )
        )

    if is_active is not None:
        query = query.filter(
            Warehouse.is_active == is_active
        )

    warehouses = (
        query
        .order_by(Warehouse.id.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    return warehouses


# GET SINGLE WAREHOUSE

@router.get(
    "/{warehouse_id}",
    response_model=WarehouseResponse
)
def get_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db)
):

    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id
    ).first()

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    return warehouse


# UPDATE WAREHOUSE

@router.put(
    "/{warehouse_id}",
    response_model=WarehouseResponse
)
def update_warehouse(
    warehouse_id: int,
    warehouse_data: WarehouseUpdate,
    db: Session = Depends(get_db)
):

    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id
    ).first()

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    update_data = warehouse_data.model_dump(
        exclude_unset=True
    )

    if "code" in update_data:

        existing = db.query(Warehouse).filter(
            Warehouse.code == update_data["code"],
            Warehouse.id != warehouse_id
        ).first()

        if existing:
            raise HTTPException(
                status_code=400,
                detail="Warehouse code already exists"
            )

    new_capacity = update_data.get(
        "capacity",
        warehouse.capacity
    )

    new_used_capacity = update_data.get(
        "used_capacity",
        warehouse.used_capacity
    )

    if new_used_capacity > new_capacity:
        raise HTTPException(
            status_code=400,
            detail="Used capacity cannot exceed total capacity"
        )

    for key, value in update_data.items():

        setattr(warehouse, key, value)

    db.commit()

    db.refresh(warehouse)

    return warehouse


# DELETE WAREHOUSE

@router.delete("/{warehouse_id}")
def delete_warehouse(
    warehouse_id: int,
    db: Session = Depends(get_db)
):

    warehouse = db.query(Warehouse).filter(
        Warehouse.id == warehouse_id
    ).first()

    if not warehouse:
        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    db.delete(warehouse)

    db.commit()

    return {
        "message": "Warehouse deleted successfully"
    }