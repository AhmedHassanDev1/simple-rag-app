from pydantic import BaseModel, Field
from typing import Optional, Literal


class ChatCreate(BaseModel):
    space_id: str = Field(
        ..., description="The ID of the space to which the chat belongs."
    )
    title: Optional[str] = None


class MessageCreate(BaseModel):

    role: str = Literal["user", "assistant"]

    content: str = Field(
        ..., description="The content of the message is requied."
    )
