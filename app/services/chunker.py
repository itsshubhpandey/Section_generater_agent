from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


class DocumentChunker:

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200
    ):

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ]
        )

    # -----------------------------------
    # Chunk Plain Text
    # -----------------------------------

    def chunk_text(self, text: str):

        chunks = self.text_splitter.split_text(text)

        return chunks

    # -----------------------------------
    # Chunk Section-wise Content
    # -----------------------------------

    def chunk_sections(self, sections: dict):

        final_chunks = []

        for heading, content in sections.items():

            chunks = self.text_splitter.split_text(
                content
            )

            for idx, chunk in enumerate(
                chunks,
                start=1
            ):

                final_chunks.append(
                    {
                        "section": heading,
                        "chunk_id": idx,
                        "content": chunk
                    }
                )

        return final_chunks