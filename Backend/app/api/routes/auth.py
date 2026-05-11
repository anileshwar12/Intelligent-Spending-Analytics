from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User

from app.schemas.auth import (
    UserLogin,
    UserRegister,
    TokenResponse
)

from app.services.auth_service import (
    get_user_by_email,
    create_user
)

from app.core.security import (
    verify_password,
    create_access_token,
    get_current_user
)

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.get("/me")
def get_me(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "name": current_user.name
    }


@router.post("/register")
def register(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):
    existing_user = get_user_by_email(
        db,
        user_data.email
    )
    
    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )
    user = create_user(
        db,
        user_data
    )
    
    return {
        "message": "User Registered Successfully",
        "user_id":user.id
    }
    

@router.post("/login")
def login(
    user_data: UserLogin,
    db:Session = Depends(get_db)
):
    user = get_user_by_email(
        db,
        user_data.email
    )
    
    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
        
    valid_password = verify_password(
        user_data.password,
        user.hashed_password
    )
    
    if not valid_password:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
        
    access_token = create_access_token(
        data= {
            "sub": str(user.id)
        }
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
    