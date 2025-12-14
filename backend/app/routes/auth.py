from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models import User
from app.deps import get_db
from app.auth import create_access_token

router = APIRouter(prefix="/api/auth")

@router.post("/register")
def register(email: str, password: str, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == email).first():
        raise HTTPException(400, "User exists")
    user = User(email=email, password=password)
    db.add(user)
    db.commit()
    return {"msg": "registered"}

@router.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == email, User.password == password).first()
    if not user:
        raise HTTPException(401)
    token = create_access_token({"sub": user.email, "admin": user.is_admin})
    return {"access_token": token}
