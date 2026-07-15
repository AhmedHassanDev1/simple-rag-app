import bcrypt
import jwt
from app.modules.auth.schema import UserResponse
from dotenv import load_dotenv

import os 
load_dotenv()

jwt_access_secret=os.getenv("JWT_ACCESS_SECRET_KEY")
jwt_refresh_secret=os.getenv("JWT_REFRESH_SECRET_KEY")

ALGORITHM = "HS256"


def password_hash(password:str):
    return bcrypt.hashpw( 
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

def verify_password(password: str, password_hash: str) -> bool:
    return bcrypt.checkpw(
        password.encode("utf-8"),
        password_hash.encode("utf-8"),
    )    
    
def genJWT(user:UserResponse,exp:str,secret:str):
    payload={
        "id":user.id,
        "email":user.email,
        "full_name":user.full_name,
        "exp":exp
    }
    token = jwt.encode(payload, secret, algorithm=ALGORITHM)

    return token    




