from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models, schemas

router = APIRouter(prefix="/users", tags=["Users"])


# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE
@router.post("/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = models.User(
        full_name=user.full_name,
        username=user.username,
        email=user.email,
        phone=user.phone,
        age=user.age,
        gender=user.gender,
        address=user.address,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


# READ ALL
@router.get("/")
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()


# READ ONE
@router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# UPDATE
@router.put("/{user_id}")
def update_user(
    user_id: int, updated: schemas.UserCreate, db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(models.User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.full_name = updated.full_name
    user.username = updated.username
    user.email = updated.email
    user.phone = updated.phone
    user.age = updated.age
    user.gender = updated.gender
    user.address = updated.address

    db.commit()
    db.refresh(user)
    return user


# DELETE
@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()
    return {"message": "User deleted"}
