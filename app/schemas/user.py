from typing import Optional
from pydantic import BaseModel, EmailStr, Field, validator
from datetime import datetime


class UserBase(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    full_name: Optional[str] = None


class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=32)
    
    
    @validator('password')
    def validate_password(cls, v):
        if not any(char.isdigit() for char in v):
            raise ValueError('Password must contain at least one digit')
        if not any(char.isupper() for char in v):
            raise ValueError('Password must contain at least one uppercase letter')
        return v
    
    
class UserUpdate(UserBase):
    password: Optional[str] = None
    
    
class UserResponse(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attribute = True
        
        
class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = 'bearer'
    
class TokenPayload(BaseModel):
    sub: str
    exp: str
    
class LoginRequest(BaseModel):
    username: str
    password: str
    
    
class RefreshTokenRequest(BaseModel):
    refresh_token: str
    
    