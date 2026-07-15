from app.integrations.qdrant.client import client
from qdrant_client.models import PointStruct

from uuid import uuid4


async def store_embeddings_in_qdrant(
    embeddings: list[list[float]],
    chunks: list[str],
    document_id: str,
    user_id: str,
    space_id: str,
    filename: str,
):

    points = [
        PointStruct(
            id=str(uuid4()),
            vector=embedding,
            payload={
                "text": chunk,
                "doc_id": document_id,
                "user_id": user_id,
                "space_id": space_id,
                "filename": filename,
                "chunk_index": index,
            },
        )
        for index, (chunk, embedding) in enumerate(zip(chunks, embeddings))
    ]

    client.upsert(
        collection_name="documents",
        points=points,
    )
