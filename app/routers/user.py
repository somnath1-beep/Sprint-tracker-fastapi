from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from ..database import get_db
from app import models
from ..import utils

from app import schemas

router = APIRouter(prefix="/users", tags=["users"])
@router.post("/",response_model=schemas.UserResponse)
def create_user(user:schemas.CreateUser, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    print(user)
    if db_user:
        raise HTTPException(status_code=400, detail="User already registered")
    hashed_password = utils.hash_password(user.password)
    new_user = models.User(email=user.email, password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
@router.get("/", response_model=List[schemas.UserResponse])
def get_all_user(db:Session=Depends(get_db)):
    users = db.query(models.User).all()
    return users
