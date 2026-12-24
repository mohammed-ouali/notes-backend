from fastapi import APIRouter

from app.api.routers import auth, folders, notes
from app.api.routers import (
    users
)

api_router = APIRouter()

api_router.include_router(users.router)
api_router.include_router(folders.router)
api_router.include_router(notes.router)
api_router.include_router(auth.router)