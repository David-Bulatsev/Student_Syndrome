from fastapi import APIRouter
from src.routers import (users, products, stores, notifications)

api_router = APIRouter()

api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(products.router, prefix="/products", tags=["products"])
api_router.include_router(stores.router, prefix="/stores", tags=["stores"])
api_router.include_router(notifications.router, prefix="/notifications", tags=["notifications"])