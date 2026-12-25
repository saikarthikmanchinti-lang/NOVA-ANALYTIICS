from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from app.core.security import create_access_token

router = APIRouter(prefix="/auth", tags=["Authentication"])

class LoginRequest(BaseModel):
    username: str
    password: str

class RegisterRequest(BaseModel):
    username: str
    email: str
    password: str

@router.post("/login")
def login(req: LoginRequest):
    # Support any login for easy testing while verifying non-empty username
    if not req.username:
        raise HTTPException(status_code=400, detail="Username is required")
    token = create_access_token(req.username)
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "username": req.username,
            "role": "Lead Data Scientist",
            "avatar": f"https://api.dicebear.com/7.x/bottts/svg?seed={req.username}"
        }
    }

@router.post("/guest")
def guest_login():
    token = create_access_token("guest_analyst", role="Guest ML Engineer")
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "username": "guest_analyst",
            "role": "Guest ML Engineer",
            "avatar": "https://api.dicebear.com/7.x/bottts/svg?seed=nova_guest"
        }
    }

@router.get("/me")
def get_current_user():
    return {
        "username": "nova_user",
        "role": "Lead Data Scientist",
        "avatar": "https://api.dicebear.com/7.x/bottts/svg?seed=nova"
    }
