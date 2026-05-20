from app.services.document_loader import (
    DocumentProcessor
)

from app.services.chunker import (
    DocumentChunker
)

from app.services.embedding_service import (
    EmbeddingService
)

from app.services.qdrant_service import (
    QdrantService
)


# -----------------------------------
# Create Services
# -----------------------------------

processor = DocumentProcessor()

chunker = DocumentChunker()

embedding_service = EmbeddingService()

qdrant_service = QdrantService(
    collection_name="CPDocumentsDeepseek"
)


# -----------------------------------
# Load Document Node
# -----------------------------------

def load_document_node(state):

    file_path = state["file_path"]

    result = processor.read_document(
        file_path
    )

    return {
        "raw_text": result["text"],
        "sections": result["sections"]
    }


# -----------------------------------
# Chunk Sections Node
# -----------------------------------

def chunk_sections_node(state):

    sections = state["sections"]

    chunked_chunks = (
        chunker.chunk_sections(
            sections
        )
    )

    return {
        "chunked_chunks": chunked_chunks
    }


# -----------------------------------
# Embedding Node
# -----------------------------------

def embedding_node(state):

    chunked_chunks = state[
        "chunked_chunks"
    ]

    embedded_chunks = (
        embedding_service.embed_sections(
            chunked_chunks
        )
    )

    return {
        "embedded_chunks": embedded_chunks
    }


# -----------------------------------
# Store in Qdrant Node
# -----------------------------------

def qdrant_store_node(state):

    qdrant_service.store_embeddings(

        embedded_chunks=state[
            "embedded_chunks"
        ],

        company_id=state[
            "company_id"
        ],

        file_path=state[
            "file_path"
        ]
    )

    return {
        "vector_store_status": "success"
    }
