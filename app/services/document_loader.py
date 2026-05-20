from collections import defaultdict
from unstructured.partition.auto import partition
from unstructured.documents.elements import Title


class DocumentProcessor:

    def read_document(self, file_path):

        elements = partition(
            filename=file_path,
            languages=["eng"]
        )

        text = "\n".join(
            element.text
            for element in elements
            if hasattr(element, "text")
        )

        sections = self.split_by_headings(elements)

        return {
            "text": text,
            "sections": sections
        }

    # -----------------------------------
    # Split By Headings
    # -----------------------------------

    def split_by_headings(self, elements):

        sections = defaultdict(list)

        current_heading = "General"

        for element in elements:

            if not hasattr(element, "text"):
                continue

            if isinstance(element, Title):

                current_heading = element.text

            else:

                sections[current_heading].append(
                    element.text
                )

        return {
            heading: "\n".join(content)
            for heading, content in sections.items()
        }