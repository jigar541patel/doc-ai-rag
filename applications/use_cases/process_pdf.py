from utils.text_chunker import chunk_text
from domain.models import Document

def process_pdf(pdf_path, pdf_extractor, embedding_service, vector_store_cls):
    text = pdf_extractor.extract(pdf_path)
    chunks = chunk_text(text)

    embeddings = embedding_service.embed(chunks)
    vector_store = vector_store_cls(embeddings)
    print("TEXT LENGTH:", len(text))
    print("CHUNKS COUNT:", len(chunks))
    return Document(text=text, chunks=chunks), vector_store