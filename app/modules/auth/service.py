from .security import (
    password_hash,
    verify_password,
    genJWT,
    jwt_access_secret,
    jwt_refresh_secret,
)
from app.modules.users.repository import create_user, get_user_By_email,update_email_verified
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException, status
import app.integrations.redis.cacheService as cache



async def sign_up_service(full_name: str, email: str, password: str):
    hash = password_hash(password)
    print(hash)
    await create_user(full_name=full_name, email=email, password_hash=hash)
     
    

async def login_service(email: str, password: str):
    user = await get_user_By_email(email)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    if not verify_password(password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password.",
        )

    if not user.is_active:
        raise HTTPException(status_code=403, detail="Please verify your email first.")
    access_token = genJWT(
        user=user,
        exp=datetime.now(timezone.utc) + timedelta(hours=1),
        secret=jwt_access_secret,
    )

    refresh_token = genJWT(
        user=user,
        exp=datetime.now(timezone.utc) + timedelta(days=15),
        secret=jwt_refresh_secret,
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "user": user,
    }


async def verify_email_service(email: str, code: str):
    user = await get_user_By_email(email)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found."
        )

    saved_code = await cache.get(f"verify_email:{email}")

    if saved_code is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Verification code expired."
        )

    if saved_code != code:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid verification code."
        )

    await cache.delete(f"verify_email:{email}")
    
    await update_email_verified(user.id)
    
    jwt_access_token_exp = datetime.now(timezone.utc) + timedelta(hours=1)
    jwt_refresh_token_exp = datetime.now(timezone.utc) + timedelta(days=15)
    refresh_token = genJWT(
        user=user, exp=jwt_refresh_token_exp, secret=jwt_refresh_secret
    )
    access_token = genJWT(user=user, exp=jwt_access_token_exp, secret=jwt_access_secret)
    return {"refresh_token": refresh_token, "access_token": access_token}

