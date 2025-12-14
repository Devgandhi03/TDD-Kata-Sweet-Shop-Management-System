from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models import Sweet
from app.deps import get_db

router = APIRouter(prefix="/api/sweets")

@router.post("")
def add_sweet(name: str, category: str, price: float, quantity: int, db: Session = Depends(get_db)):
    sweet = Sweet(name=name, category=category, price=price, quantity=quantity)
    db.add(sweet)
    db.commit()
    return sweet

@router.get("")
def list_sweets(db: Session = Depends(get_db)):
    return db.query(Sweet).all()
