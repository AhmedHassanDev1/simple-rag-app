import shutil
from fastapi import HTTPException, UploadFile
from langchain_text_splitters import RecursiveCharacterTextSplitter
import pymupdf
from uuid import uuid4
from pathlib import Path
import os

from app.integrations.postgres.client import SessionLocal
from app.modules.resources.model import Resource
from .schemas import StoredFile
from dotenv import load_dotenv
from app.integrations.qdrant.qdrantService import store_embeddings_in_qdrant
from app.ai.embeddings.embeddingService import create_embedding

load_dotenv()


async def storage_file(file: UploadFile) -> StoredFile:

    upload_dir = Path(os.getenv("STORAGE_PATH"))
    upload_dir.mkdir(exist_ok=True)

    extension = Path(file.filename).suffix
    filename = f"{uuid4()}{extension}"

    destination_path = upload_dir / filename

    with open(destination_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return StoredFile(
        path=str(destination_path),
        filename=filename,
        original_filename=file.filename,
    )


async def extract_text_from_pdf(file_path: str) -> str:
    text = ""

    with pymupdf.open(file_path) as pdf:
        for page in pdf:
            text += page.get_text()

    return text


async def document_validation(file: UploadFile):
    ALLOWED_TYPES = {"application/pdf", "text/plain"}

    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(status_code=400, detail="Unsupported file type")


async def document_chunking(text: str) -> list[str]:
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_text(text)
    return chunks


async def process_document(
    stored_file: StoredFile, resource_id: str, space_id: str, user_id: str
):

    try:
        db = SessionLocal()
        resource = db.get(Resource, resource_id)

        text = await extract_text_from_pdf(file_path=stored_file.path)
   
        chunks = await document_chunking(text)
     
        embeddings =  create_embedding(chunks)
  
        await store_embeddings_in_qdrant(
            chunks=chunks,
            embeddings=embeddings,
            document_id=resource_id,
            user_id=user_id,
            space_id=space_id,
            filename=stored_file.filename,
        )
    except Exception as e:
        print(f"Error processing document: {e}")
