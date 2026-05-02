import gradio as gr
import tempfile
import os

from infrastructure.pdf.pymupdf_service import PyMuPDFService
from infrastructure.embeddings.sentence_transformer_service import SentenceTransformerService
from infrastructure.vectorstore.faiss_store import FAISSStore
from infrastructure.qa.huggingface_qa import HuggingFaceQA

from applications.use_cases.process_pdf import process_pdf
from applications.use_cases.ask_question import ask_question

# Init services
pdf_service = PyMuPDFService()
embedding_service = SentenceTransformerService()
qa_service = HuggingFaceQA()

document_cache = None
vector_store_cache = None


def upload_pdf(file):
    global document_cache, vector_store_cache

    if file is None:
        return "Please upload a file"

    path = file.name  # ✅ FIX

    document, vector_store = process_pdf(
        path,
        pdf_service,
        embedding_service,
        FAISSStore
    )

    document_cache = document
    vector_store_cache = vector_store

    return "✅ PDF processed successfully"

def ask(query):
    if not document_cache:
        return "Upload PDF first"

    result = ask_question(
        query,
        document_cache,
        vector_store_cache,
        embedding_service,
        qa_service
    )

    return f"Answer: {result.answer}\n\nSource:\n{result.source[:300]}"


with gr.Blocks() as demo:
    gr.Markdown("# 📄 Clean Architecture Document AI")

    file = gr.File(file_types=[".pdf"])
    btn1 = gr.Button("Process PDF")
    status = gr.Textbox()

    question = gr.Textbox()
    btn2 = gr.Button("Ask")
    output = gr.Textbox()

    btn1.click(upload_pdf, inputs=file, outputs=status)
    btn2.click(ask, inputs=question, outputs=output)

demo.launch()