# Notes API

### An asynchronous REST API built with FastAPI for managing hierarchical folders, notes, and validated file attachments. It includes JWT access/refresh authentication, Argon2 password hashing, ownership-enforced authorization, and S3-compatible object storage via MinIO.

## Tech Stack

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square)
![MinIO](https://img.shields.io/badge/MinIO-C72E49?style=flat-square&logo=minio&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

## System Architecture

```mermaid
flowchart TD
    Client["HTTP Client"]
    Router["API Router"]
    Service["Service Layer"]
    Repository["Repository Layer"]
    StorageAdapter["Storage Adapter"]
    Database[("PostgreSQL")]
    MinIO[("MinIO")]

    Client --> Router
    Router --> Service
    Service --> Repository
    Service --> StorageAdapter
    Repository --> Database
    StorageAdapter --> MinIO
```

## Entity Relationship Diagram

```mermaid
erDiagram
    USER ||--o{ NOTE : owns
    USER ||--o{ FOLDER : owns
    FOLDER o|--o{ FOLDER : contains
    FOLDER o|--o{ NOTE : contains
    NOTE ||--o{ ATTACHMENT : has

    USER {
        int id PK
        string email UK
        string password_hash
    }

    FOLDER {
        int id PK
        int user_id FK
        int parent_id FK
        string name
    }

    NOTE {
        int id PK
        int user_id FK
        int folder_id FK
        string title
        text content
    }

    ATTACHMENT {
        int id PK
        int note_id FK
        string object_key UK
        string content_type
        int size_bytes
    }
```

## Local Setup

Configure `.env` with your PostgreSQL credentials, JWT secret, and MinIO settings then run:

```bash
docker compose up -d --build
```

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
- **OpenAPI Spec:** http://localhost:8000/openapi.json

## Tests

```bash
pytest -q
pytest tests/unit -q
pytest tests/integration -q
```
