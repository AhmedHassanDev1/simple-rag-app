from app.integrations.postgres.client import SessionLocal
from .repository import create_chat, delete_chat, create_message,get_chat_by_id
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models import Chat, Message
from fastapi import HTTPException

async def get_chat_by_id_service(chat_id:str,db:Session):
      chat=await get_chat_by_id(chat_id=chat_id,db=db) 
      return chat
  
def create_chat_service(space_id: str, title: str, db: Session):
    return create_chat(space_id=space_id, title=title, db=db)


def delete_chat_service(chat_id: str, db: Session):
    return delete_chat(chat_id=chat_id, db=db)


def create_message_service(chat_id: str, content: str, role, state: str):
    db = SessionLocal()
    stmt = select(Chat).where(Chat.id == chat_id)
    chat = db.scalar(stmt)
    if chat is None:
        raise HTTPException(status_code=404, detail="Chat not found")
    return create_message(
        chat_id=chat_id, content=content, role=role, state=state, db=db
    )
