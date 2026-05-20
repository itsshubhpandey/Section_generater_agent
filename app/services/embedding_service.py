from sentence_transformers import (
    SentenceTransformer
)


class EmbeddingService:

    def __init__(
        self,
        model_name: str = "all-MiniLM-L6-v2"
    ):

        self.model = SentenceTransformer(
            model_name
        )

    # -----------------------------------
    # Single Text Embedding
    # -----------------------------------

    def embed_text(self, text: str):

        embedding = self.model.encode(text)

        return embedding.tolist()

    # -----------------------------------
    # Multiple Chunks Embedding
    # -----------------------------------

    def embed_chunks(self, chunks: list):

        embeddings = self.model.encode(chunks)

        return embeddings.tolist()

    # -----------------------------------
    # Structured Chunk Embedding
    # -----------------------------------

    def embed_sections(
        self,
        chunked_sections: list
    ):

        embedded_sections = []

        for chunk in chunked_sections:

            embedding = self.model.encode(
                chunk["content"]
            )

            embedded_sections.append(
                {
                    "section": chunk["section"],
                    "chunk_id": chunk["chunk_id"],
                    "content": chunk["content"],
                    "embedding": embedding.tolist()
                }
            )

        return embedded_sections