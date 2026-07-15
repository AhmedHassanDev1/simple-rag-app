from fastapi import FastAPI
from app.modules.resources.router import documentsRouter
from app.modules.chat.router import chatRouter
from app.modules.auth.router import AuthRouter
from app.modules.spaces.router import SpaceRouter
import torch 
print(torch.__version__)
print(torch.version.cuda)
print(torch.cuda.is_available())

if torch.cuda.is_available():
    print(torch.cuda.get_device_name(0))

app=FastAPI()

app.include_router(documentsRouter)
app.include_router(chatRouter)
app.include_router(AuthRouter)
app.include_router(SpaceRouter)

