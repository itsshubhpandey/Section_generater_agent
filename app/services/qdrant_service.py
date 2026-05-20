import uuid
from pathlib import Path

from qdrant_client import QdrantClient
from qdrant_client.models import (
    PointStruct
)


class QdrantService:

    def __init__(
        self,
        collection_name: str,
        host: str = "localhost",
        port: int = 6333
    ):

        self.collection_name = collection_name

        self.client = QdrantClient(
            host=host,
            port=port
        )

    # -----------------------------------
    # Store Chunk Embeddings
    # -----------------------------------

    def store_embeddings(
        self,
        embedded_chunks: list,
        company_id: str,
        file_path: str
    ):

        file_name = Path(file_path).name

        points = []

        for chunk in embedded_chunks:

            point = PointStruct(

                id=str(uuid.uuid4()),

                vector=chunk["embedding"],

                payload={

                    "field_id": str(
                        uuid.uuid4()
                    ),

                    "company_id": company_id,

                    "file_name": file_name,

                    "section": chunk["section"],

                    "chunk_id": chunk["chunk_id"],

                    "content": chunk["content"]
                }
            )

            points.append(point)

        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

        print(
            f"Stored {len(points)} embeddings successfully."
        )