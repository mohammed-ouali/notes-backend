# Notes Backend

A REST API for managing notes, folders, and file attachments, with account registration and token-based authentication. 
Protected resources require authorization.

## Tech Stack

- **API:** FastAPI, Pydantic, Uvicorn
- **Database:** PostgreSQL, SQLAlchemy 2 (async), Alembic
- **Authentication:** JWT access and refresh tokens, Argon2 password hashing
- **Object storage:** MinIO (S3-compatible)
- **Testing:** Pytest, pytest-asyncio
- **Deployment:** Docker, Docker Compose

## Architecture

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

## Data Model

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

## API Overview

All endpoints are versioned under `/api/v1`.

| Area | Endpoints |
|---|---|
| Authentication | `POST /auth/register`, `POST /auth/login`, `POST /auth/refresh` |
| User | `GET /users/me`, `POST /users/me/change-password`, `DELETE /users/me` |
| Notes | `GET/POST /notes`, `GET/PUT/DELETE /notes/{note_id}` |
| Folders | `GET/POST /folders`, `GET/PATCH/DELETE /folders/{folder_id}`, `GET /folders/{folder_id}/children`, `GET /folders/{folder_id}/notes` |
| Attachments | `GET/POST /notes/{note_id}/attachments`, `GET/DELETE /notes/{note_id}/attachments/{attachment_id}` |

Notes and folders listing endpoints support pagination, search, and sorting. Notes can be filtered by folder. Folder operations validate ownership and prevent invalid or circular parent relationships.

### Attachments

Supported content types:

- `image/png`
- `image/jpeg`
- `application/pdf`

Uploads are checked against content type, file signature, per-file size limit, and per-note aggregate size limit. Access to an attachment is authorized through ownership of its parent note.

## Getting Started

### Prerequisites

- Python 3
- PostgreSQL
- MinIO
- Docker Engine or Docker Desktop with Docker Compose

### Environment Configuration

Create a local `.env` file using the configuration expected by `app/core/config.py`. Set the database URL, JWT secret, and MinIO endpoint and credentials.

Example database URL:

```text
postgresql+asyncpg://username:password@localhost:5432/notes
```

Use the environment variables and port mappings defined in the repository's Docker Compose configuration.

### Run with Docker Compose

From the repository root:

```bash
docker compose up --build
```

View service logs:

```bash
docker compose logs -f
```

Stop services without deleting persisted volumes:

```bash
docker compose down
```

## API Documentation

When the API is running:

- **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)
- **OpenAPI schema:** [http://localhost:8000/openapi.json](http://localhost:8000/openapi.json)

## Testing

Run the complete test suite:

```bash
pytest -q
```

Run test groups separately:

```bash
pytest tests/unit -q
pytest tests/integration -q
```

Integration tests require a configured test database. Check `tests/conftest.py` and the test environment before running them. Never point tests at production data.
