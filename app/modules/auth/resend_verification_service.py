import secrets

from fastapi import HTTPException, status

from app.integrations.email.emailService import send_email
from app.modules.users.repository import get_user_By_email
import app.integrations.redis.cacheService as cache


async def resend_verification_service(email: str):
    user = await get_user_By_email(email)

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="User not found."
        )
  
    if user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Email already verified."
        )

    code = f"{secrets.randbelow(1_000_000):06}"  

    await cache.set(
        f"verify_email:{email}",
        code,
        ex=2000,
    )

    await send_email(
        email=user.email,
        subject="Verify your email",
        body=f"""
        <h2>Email Verification</h2>

        <p>Your verification code is:</p>

        <h1>{code}</h1>

        <p>This code expires in 10 minutes.</p>
    """,
    )

    return {"message": "Verification code sent."}
