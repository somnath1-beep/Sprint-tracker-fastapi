from jose import JWTError, jwt
from datetime import datetime, timedelta
from fastapi import HTTPException, status
# from requests import Session
from sqlalchemy.orm import Session

from app import models
from app.database import get_db
from .config import settings
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTE = settings.access_token_expire_minutes

def create_access_token(data:dict):
    to_encode = data.copy()
    expire = datetime.now()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTE)
    to_encode.update({"exp":int(expire.timestamp())})
    encode_jwt = jwt.encode(to_encode,SECRET_KEY,ALGORITHM)
    return encode_jwt
def verify_access_token(token:str,credentials_exception):
    try:
        payload = jwt.decode(token,SECRET_KEY,ALGORITHM)
        id = payload.get("user_id")
        if id is None:
            raise credentials_exception
        return id
    except JWTError:
        raise credentials_exception

def get_current_user(db:Session = Depends(get_db), token:str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=f"Could not validate credentials", headers={"WWW-Authenticate":"Bearer"})
    user_id = verify_access_token(token,credentials_exception)
    user = db.query(models.User).filter(models.User.id == user_id).first()
    return user