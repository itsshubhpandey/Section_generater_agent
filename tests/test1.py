
# from app.services.document_loader import DocumentProcessor
# from app.services.chunker import DocumentChunker
# from app.services.embedding_service import EmbeddingService




# processor = DocumentProcessor()



# # ===========================================================
# def load_document_node(file_path):

#     result = processor.read_document(
#         file_path
#     )

#     return (
#         result["text"],
#         result["sections"]
#     )

# from app.services.qdrant_service import (
#     QdrantService
# )

# # -----------------------------------
# # File Path
# # -----------------------------------

# file_path = (
#     r"data\company_docs\bharat_tech_solutions_company_profile 2.pdf"
# )

# # -----------------------------------
# # Load Document
# # -----------------------------------

# text, sections = load_document_node(
#     file_path
# )

# # -----------------------------------
# # Chunking
# # -----------------------------------

# chunker = DocumentChunker()

# chunked_sections = chunker.chunk_sections(
#     sections
# )

# # -----------------------------------
# # Embeddings
# # -----------------------------------

# embedding_service = EmbeddingService()

# embedded_chunks = (
#     embedding_service.embed_sections(
#         chunked_sections
#     )
# )

# # -----------------------------------
# # Qdrant Storage
# # -----------------------------------

# qdrant_service = QdrantService(
#     collection_name="CPDocumentsDeepseek"
# )

# qdrant_service.store_embeddings(
#     embedded_chunks=embedded_chunks,
#     company_id="COMP001",
#     file_path=file_path
# )

# # -----------------------------------
# # Debug Prints
# # -----------------------------------

# print(sections)

# print("\n====================================================\n")

# print(chunked_sections)

# print("\n====================================================\n")

# print(embedded_chunks)


# -----------------------------------
# Read Global Constitution
# -----------------------------------
file_path = "data/constitutions/Profile Constitution.md"

with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()

print(content)

print("Read Constitution Text")