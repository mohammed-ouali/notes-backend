from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware

from app.core.exceptions import DomainException
from app.core.config import settings
from app.core.storage import Storage
from app.api.router import api_router
from app.middlewares.logging import LoggingMiddleware
from app.core.exceptions import (
    domain_exception_handler,
    validation_exception_handler,
    unhandled_exception_handler,
)

app = FastAPI(
    title=settings.app_name,
    description=(
        "An asynchronous REST API built with FastAPI for managing hierarchical folders, notes, and validated file attachments." ""
        "It includes JWT access/refresh authentication, Argon2 password hashing," ""
        "ownership-enforced authorization, and S3-compatible object storage via MinIO."
        "account registration and token-based authentication. Protected "
    ),
    version=settings.api_version,
    openapi_tags=[
        {
            "name": "Authentication",
            "description": "Register accounts, sign in, and refresh access tokens.",
        },
        {
            "name": "Users",
            "description": "View and manage the authenticated user's account.",
        },
        {
            "name": "Notes",
            "description": "Create, find, and manage notes and their attachments.",
        },
        {
            "name": "Folders",
            "description": "Organize notes in folders and nested folders.",
        },
    ],
    debug=settings.debug
)

@app.get("/", summary="Check API availability", description="Confirm that the API is running.", tags=["Health"], prefix="/health")
async def root():
    return {"message": "API is running"}

app.add_exception_handler(DomainException, domain_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, unhandled_exception_handler)

app.add_middleware(LoggingMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

app.include_router(api_router, prefix="/api")

