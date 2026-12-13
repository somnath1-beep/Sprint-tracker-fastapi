from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from ..database import get_db
from app import models
from ..import utils
from app import oauth2

router = APIRouter(prefix ="/login", tags=["login"])

@router.post("/")
def login_user(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with email {form_data.username} not found")
    if not utils.verify_password(form_data.password, user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Incorrect password")
    jwt_token = oauth2.create_access_token(data={"user_id": user.id})
    return {"access_token": jwt_token, "token_type": "bearer"}
