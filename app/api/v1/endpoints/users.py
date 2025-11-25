"""
Users API endpoints
"""
from typing import List
from fastapi import APIRouter, HTTPException
from app.models.user import User, UserCreate

router = APIRouter()

# In-memory storage (replace with database in production)
users_db = [
    {"id": 1, "username": "admin", "email": "admin@example.com"},
    {"id": 2, "username": "user1", "email": "user1@example.com"},
]


@router.get("/", response_model=List[User])
async def get_users(skip: int = 0, limit: int = 100):
    """Get all users"""
    return users_db[skip : skip + limit]


@router.get("/{user_id}", response_model=User)
async def get_user(user_id: int):
    """Get a specific user by ID"""
    user = next((user for user in users_db if user["id"] == user_id), None)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.post("/", response_model=User, status_code=201)
async def create_user(user: UserCreate):
    """Create a new user"""
    # Check if username or email already exists
    if any(u["username"] == user.username for u in users_db):
        raise HTTPException(status_code=400, detail="Username already exists")
    if any(u["email"] == user.email for u in users_db):
        raise HTTPException(status_code=400, detail="Email already exists")
    
    new_id = max([user["id"] for user in users_db], default=0) + 1
    new_user = {"id": new_id, **user.dict()}
    users_db.append(new_user)
    return new_user

