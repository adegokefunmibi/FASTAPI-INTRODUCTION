import jwt
from datetime import datetime,timedelta, timezone
from dotenv import load_dotenv
from fastapi import  HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from database import get_db
from sqlalchemy.orm import Session
from model import User
import os


load_dotenv()

oath2_schema = OAuth2PasswordBearer(tokenUrl="/token")

algorithm = os.getenv("ALGORITHM")
secret_key =os.getenv ("SECRET_KEY")
EXPIRE_MIN = 30
userId = User.userId

def create_access_token(userId: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(EXPIRE_MIN)
    payload = {
        "sub": userId,
        "exp": expire
    }

    token = jwt.encode(
        payload,
        secret_key,
        algorithm=algorithm
        
    )
    return token

def decode_token(token: str):
    try:
        payload=jwt.decode(
            token,
            secret_key,
            algorithms=algorithm
        )
        userId: str= payload.get("sub")
        if not userId:
            raise HTTPException(
                status_code=402,
                detail="Invalid userId"
            )
        return userId
    except jwt.ExpiredSignatureError:
        raise HTTPException(
        status_code= 401,
        detail= "Expired token"
    ) 
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=403,
            detail="Invalid token"
        )

    

def get_current_user(token: str=Depends(oath2_schema), db:Session=Depends(get_db)) -> str:
    userid = decode_token(token)

    user = db.query(User).filter(User.userId == userid).first()

    if not user:
        raise HTTPException(
            status_code = 404,
            detail = "user not found"
        )

    return user