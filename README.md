# scCANE Backend

A FastAPI-based backend server with a clean, modular architecture.

## Features

- FastAPI framework with automatic API documentation
- Structured project layout with separation of concerns
- Pydantic models for data validation
- CORS middleware support
- Environment-based configuration
- Example endpoints for items and users

## Project Structure

```
.
├── main.py                 # Application entry point
├── app/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── router.py   # API router
│   │       └── endpoints/  # API endpoints
│   │           ├── __init__.py
│   │           ├── items.py
│   │           └── users.py
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py       # Application configuration
│   └── models/
│       ├── __init__.py
│       ├── item.py         # Item data models
│       └── user.py         # User data models
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variables template
└── README.md
```

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file (optional, uses defaults if not present):
```bash
cp .env.example .env
```

## Running the Server

### Development mode (with auto-reload):
```bash
python main.py
```

Or using uvicorn directly:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production mode:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Documentation

Once the server is running, you can access:

- **Swagger UI**: http://localhost:8000/api/v1/docs
- **ReDoc**: http://localhost:8000/api/v1/redoc
- **OpenAPI JSON**: http://localhost:8000/api/v1/openapi.json

## API Endpoints

### Root
- `GET /` - Welcome message
- `GET /health` - Health check

### Items
- `GET /api/v1/items/` - Get all items
- `GET /api/v1/items/{item_id}` - Get item by ID
- `POST /api/v1/items/` - Create new item
- `PUT /api/v1/items/{item_id}` - Update item
- `DELETE /api/v1/items/{item_id}` - Delete item

### Users
- `GET /api/v1/users/` - Get all users
- `GET /api/v1/users/{user_id}` - Get user by ID
- `POST /api/v1/users/` - Create new user

## Configuration

Configuration is managed through environment variables (see `.env.example`). The application uses sensible defaults if environment variables are not set.

## Development

The project uses:
- **FastAPI** for the web framework
- **Pydantic** for data validation
- **Uvicorn** as the ASGI server

## License

See LICENSE file for details.

