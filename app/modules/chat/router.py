from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.modules.chat.schema import ChatCreate, MessageCreate
from app.integrations.postgres.client import get_db
from .service import create_chat_service, delete_chat_service, create_message_service ,get_chat_by_id_service
from app.ai.embeddings.embeddingService import create_embedding
from app.ai.retrieval.retrievalService import retrievalService
from app.ai.prompet.prompetService import Prompt
from sse_starlette.sse import EventSourceResponse
from app.ai.LLM.LLMService import LLM_Client
import asyncio

chatRouter = APIRouter(prefix="/chat", tags=["chat"])


@chatRouter.post("/")
def create_chat(body: ChatCreate, db: Session = Depends(get_db)):

    return create_chat_service(space_id=body.space_id, title=body.title, db=db)


@chatRouter.delete("/{chat_id}")
def delete_chat(chat_id: str, db: Session = Depends(get_db)):
    delete_chat_service(chat_id, db)
    return {"message": "chat deleted"}


@chatRouter.post("/{chat_id}/messages")
async def send_message(
    chat_id: str,
    body: MessageCreate,
    db: Session = Depends(get_db)
):  
    chat=await get_chat_by_id_service(chat_id=chat_id,db=db)
    space_id=chat.space_id
    # Save user message
    message = create_message_service(
        chat_id=chat_id,
        content=body.content,
        role="user",
        state="completed",
      
    )
    
    # Embedding
    embedding = await create_embedding([message.content])

    # Retrieval
    retrieval_results = await retrievalService(embedding[0],space_id=space_id)
   
    contexts = [
        point.payload["text"]
        for point in retrieval_results.points
    ]
   
    # Build prompt
    prompt = Prompt(
        user_message=message.content,
        contexts=contexts,
    )

    async def event_generator():
        answer = ""

        stream = await LLM_Client.aio.models.generate_content_stream(
            model="gemini-2.5-flash",
            contents=prompt,
        )

        async for chunk in stream:
            if not chunk.text:
                continue

            answer += chunk.text

            yield {
                "event": "token",
                "data": chunk.text,
            }

        # Save assistant message after streaming finishes
        create_message_service(
            chat_id=chat_id,
            content=answer,
            role="assistant",
            state="completed",
            
        )

        yield {
            "event": "completed",
            "data": "",
        }

    return EventSourceResponse(event_generator())