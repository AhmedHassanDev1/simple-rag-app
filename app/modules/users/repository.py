from sqlalchemy import select,update
from app.integrations.postgres.client import SessionLocal
from app.modules.users.model import User
from fastapi import HTTPException,status


async def get_user_By_email(email:str):
      query=select(User).where(User.email==email)
      db=SessionLocal()
      user= db.scalar(query)
      return user     
  

async def create_user(full_name:str,password_hash:str,email:str):
      db=SessionLocal()
    
      user =await get_user_By_email(email)
      if user is not None :
         raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="email already exists.")   
      newUser=User(
          full_name=full_name,
          email=email,
          password_hash=password_hash
      )       
      db.add(newUser)
      db.commit()
      db.refresh(newUser)
      return newUser 


async def update_email_verified(user_id: str):
    db = SessionLocal()
    
    db.execute(
        update(User)
        .where(User.id == user_id)
        .values(is_active=True)
    )

    db.commit()
    