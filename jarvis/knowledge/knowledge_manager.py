from knowledge.document_loader import (
    load_pdf
)

from knowledge.document_chunker import (
    chunk_text
)

from knowledge.document_indexer import (
    add_document
)


def index_pdf(path):

    text = load_pdf(path)

    chunks = chunk_text(text)

    for index, chunk in enumerate(
        chunks
    ):

        add_document(

            f"{path}_{index}",

            chunk
        )

    return (
        f"Indexed "
        f"{len(chunks)} chunks"
    )