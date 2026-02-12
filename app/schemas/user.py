from pydantic import BaseModel, EmailStr
from app.core.enums import UserRole


class UserBase(BaseModel):
    name: str
    email: EmailStr


class UserCreate(UserBase):
    role: UserRole = UserRole.member


class UserResponse(UserBase):
    id: int
    role: UserRole

    class Config:
        from_attributes = True
