from fastapi import FastAPI
from app.api.routes.auth import router as auth_router
from app.api.routes.receipts import router as receipts_router

app = FastAPI(
    title="Intelligent-Spending-Analytics",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(receipts_router)