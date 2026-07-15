from dotenv import load_dotenv
import os

import sib_api_v3_sdk
from sib_api_v3_sdk.rest import ApiException

load_dotenv()

configuration = sib_api_v3_sdk.Configuration()
configuration.api_key["api-key"] = os.getenv("BREVO_API_KEY")

api_client = sib_api_v3_sdk.ApiClient(configuration)
email_api = sib_api_v3_sdk.TransactionalEmailsApi(api_client)

EMAIL_FROM = os.getenv("EMAIL_FROM")
EMAIL_FROM_NAME = os.getenv("EMAIL_FROM_NAME", "AI Knowledge Hub")

async def send_email(
    email: str,   
    subject: str,
    body: str,
) -> bool:
    message = sib_api_v3_sdk.SendSmtpEmail(
        sender={
            "name": EMAIL_FROM_NAME,
            "email": EMAIL_FROM,
        },
        to=[
            {
                "email": email,
            }
        ],
        subject=subject,
        html_content=body,
    )

    try:
        response= email_api.send_transac_email(message)
        print(response)
        return True
    except ApiException as e:
        print(f"Failed to send email: {e}")
        return False