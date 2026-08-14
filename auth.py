import jwt
from datetime import datetime,timedelta, timezone
from dotenv import load_dotenv
from fastapi import  HTTPException
from model import User
import os




load_dotenv()

algorithm = os.getenv("ALGORITHM")
secret_key =os.getenv ("SECRET_KEY")
EXPIRE_MIN = 30
userId = User.userId

def create_access_token(userId:str) -> str:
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
        status_code= 404,
        detail= "Invalid token"
    ) 
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=404,
            detail="Invalid token"
        )

    
