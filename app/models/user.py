"""
User data models
"""
from pydantic import BaseModel, Field


class UserBase(BaseModel):
    """Base user model"""
    username: str = Field(..., description="Username", min_length=3, max_length=50)
    # email: EmailStr = Field(..., description="User email")


class UserCreate(UserBase):
    """User creation model"""
    pass


class User(UserBase):
    """User response model"""
    id: int

    class Config:
        from_attributes = True

