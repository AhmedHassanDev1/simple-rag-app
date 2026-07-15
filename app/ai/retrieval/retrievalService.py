from app.integrations.qdrant.client import client as qdrant_client
from qdrant_client import models


async def retrievalService(query_embedding: list[float], space_id: str):
    return qdrant_client.query_points(
        collection_name="documents",
        query=query_embedding,
        query_filter=models.Filter(
            must=[
                models.FieldCondition(
                    key="space_id",
                    match=models.MatchValue(
                        value=space_id,
                    ),
                )
            ]
        ),
        search_params=models.SearchParams(hnsw_ef=128, exact=False),
        limit=5,
    )
