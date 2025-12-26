from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)
@router.post("/", response_model=schemas.UserRead)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # Check if email already exists
    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = models.User(
        email=user.email,
        name=user.name,
        level=user.level
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.get("/", response_model=list[schemas.UserRead])
def get_users(db: Session = Depends(get_db)):
    users = db.query(models.User).all()
    return users

@router.get("/search", response_model=list[schemas.UserRead])
def search_users(
    name: str | None = None,
    level: int | None = None,
    min_level: int | None = None,
    created_after: str | None = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.User)

    if name:
        query = query.filter(models.User.name == name)

    if level is not None:
        query = query.filter(models.User.level == level)
    
    if min_level is not None:
        query = query.filter(models.User.level >= min_level)

    if created_after is not None:
        query = query.filter(models.User.created_at > created_after)
    users = query.all()
    return users

@router.get("/{user_id}", response_model=schemas.UserRead)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user


