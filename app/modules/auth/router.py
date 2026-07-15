from fastapi import APIRouter, Response

from app.modules.auth.resend_verification_service import resend_verification_service
from app.modules.auth.schema import (
    ResendVerificationRequest,
    SignUpRequest,
    SignInRequest,
    VerifyEmailRequest,
)
from app.modules.auth.service import (
    sign_up_service,
    login_service,
    verify_email_service,
)

AuthRouter = APIRouter(prefix="/auth", tags=["auth"])


@AuthRouter.post("/sign-up")
async def sign_up(body: SignUpRequest):
    await sign_up_service(
        full_name=body.full_name,
        email=body.email,
        password=body.password,
    )

    return {"message": "create new Account."}


@AuthRouter.post("/sign-in")
async def sign_in(body: SignInRequest, res: Response):

    tokens = await login_service(
        email=body.email,
        password=body.password,
    )

    res.set_cookie(
        key="access-token",
        value=tokens["access_token"],
        max_age=60 * 60,
        httponly=True,
    )
    res.set_cookie(
        key="refresh-token",
        value=tokens["refresh_token"],
        max_age=15 * 24 * 60 * 60,
        httponly=True,
    )
    return {"message": "login."}


@AuthRouter.post("/verify-email")
async def verify_email(body: VerifyEmailRequest, res: Response):
    tokens = await verify_email_service(
        email=body.email,
        code=body.code,
    )
    res.set_cookie(
        key="access-token",
        value=tokens["access_token"],
        max_age=60 * 60,
        httponly=True,
    )
    res.set_cookie(
        key="refresh-token",
        value=tokens["refresh_token"],
        max_age=15 * 24 * 60 * 60,
        httponly=True,
    )
    

@AuthRouter.post("/resend-verification")
async def resend_verification(body: ResendVerificationRequest):
    return await resend_verification_service(
        email=body.email,
    )
