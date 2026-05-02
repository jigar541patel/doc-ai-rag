import fitz
from domain.interfaces import PDFExtractor

class PyMuPDFService(PDFExtractor):
    def extract(self, path: str) -> str:
        doc = fitz.open(path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text