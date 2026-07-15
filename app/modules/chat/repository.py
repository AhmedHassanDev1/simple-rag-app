from sqlalchemy.orm import Session
from app.models import Chat, Message
from fastapi import HTTPException
from sqlalchemy import select

async def get_chat_by_id(chat_id:str,db: Session):
    query=select(Chat).where(Chat.id==chat_id)
    chat= db.scalar(query)
    return chat     

def create_chat(space_id: str, title: str, db: Session):
    chat = Chat(space_id=space_id, title=title or "New Chat")
    db.add(chat)
    db.commit()
    db.refresh(chat)
    return chat


def delete_chat(chat_id: str, db: Session):
    chat = db.get(Chat, chat_id)
    if chat is None:
        raise HTTPException(status_code=404, detail="Chat not found")
    print(chat)
    db.delete(chat)
    db.commit()


def create_message(chat_id: str, role: str, content: str, state: str, db: Session):

    message = Message(chat_id=chat_id, role=role, content=content, state=state)
    db.add(message)
    db.commit()
    db.refresh(message)
    return message
