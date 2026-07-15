from typing import Annotated
from fastapi import (
    APIRouter,
    File,
    Form,
    UploadFile,
    BackgroundTasks,
    HTTPException,
    Depends,
)

from uuid_utils import uuid4
from pathlib import Path
from sqlalchemy.orm import Session
from app.integrations.postgres.client import get_db
from .repository import create_resource_entry
from .service import document_validation, storage_file, process_document
from app.integrations.db import Base

documentsRouter = APIRouter(prefix="/documents", tags=["documents"])


@documentsRouter.post("/upload")
async def upload_document(
    background_tasks: BackgroundTasks,
    space_id: Annotated[str, Form()],
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):

    try:
        await document_validation(file)
        stored_file = await storage_file(file)
        mime_type = file.content_type
        size = file.size
        user_id = "9c67ed19-97cc-4d47-85f3-eb3ede8c0d3e"
        resource = create_resource_entry(
            resource_id=str(uuid4()),
            file_path=stored_file.path,
            filename=stored_file.filename,
            user_id=user_id,
            space_id=space_id,
            original_filename=stored_file.original_filename,
            mime_type=mime_type,
            size=size,
            db=db,
        )

        background_tasks.add_task(
            process_document,
            stored_file,
            resource.id,
            user_id=user_id,
            space_id=space_id,
        )
        return {"message": "Document uploaded and processed successfully"}
    except Exception as e:
        if stored_file:
            Path(stored_file.path).unlink(missing_ok=True)
        raise
