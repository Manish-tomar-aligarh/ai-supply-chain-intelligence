from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.products import router as products_router
from app.api.suppliers import router as suppliers_router
from app.api.warehouses import router as warehouses_router




app = FastAPI(
    title="SupplyMind API",
    description=(
        "AI-powered supply chain and "
        "inventory intelligence platform."
    ),
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(products_router)
app.include_router(suppliers_router)
app.include_router(warehouses_router)


@app.get("/")
def root():

    return {
        "message": "SupplyMind API is running",
        "status": "success",
    }


@app.get("/api/health")
def health_check():

    return {
        "status": "healthy",
        "service": "SupplyMind Backend",
    }