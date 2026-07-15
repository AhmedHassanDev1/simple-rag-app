from qdrant_client import QdrantClient
from dotenv import load_dotenv
import os
load_dotenv()

client = QdrantClient(url=os.getenv("QDRANT_URL"))