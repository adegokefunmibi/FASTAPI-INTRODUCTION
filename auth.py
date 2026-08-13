import jwt
from datetime import datetime,timedelta, timezone
from dotenv import load_dotenv
import os

load_dotenv()

algorithm = os.getenv("ALGORITHM")
secret_key =os.getenv ("SECRET_KEY")
EXPIRE_MIN = 30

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



