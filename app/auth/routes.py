from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from app.db import get_db
from app.auth.models import User
from app.auth.schemas import UserCreate

router = APIRouter()

# 🔐 Use Argon2 (no password length limit)
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

@router.post("/register")
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    # 1️⃣ Check if passwords match
    if user.password != user.confirm_password:
        raise HTTPException(status_code=400, detail="Passwords do not match")
    
    # 2️⃣ Check if email already exists
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # 3️⃣ Hash password securely
    hashed_password = pwd_context.hash(user.password)

    # 4️⃣ Create and save new user
    new_user = User(
        full_name=user.full_name,
        email=user.email,
        password=hashed_password,
        company=user.company,
        terms_accepted=user.terms_accepted
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return {"message": "User registered successfully", "user": new_user.email}


@router.post("/login")
def login_user(email: str, password: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == email).first()
    if not user or not pwd_context.verify(password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": "Login successful", "user": user.email}
