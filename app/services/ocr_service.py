import os
from google.cloud import documentai_v1 as documentai
from pydantic import BaseModel

class OCRResult(BaseModel):
    text: str
    pages: list
    entities: list

class OCRService:

    def __init__(self):
        self.project_id = os.getenv("GCP_PROJECT_ID")
        self.location = os.getenv("GCP_LOCATION", "us")
        self.processor_id = os.getenv("GCP_PROCESSOR_ID")

        # Initialize Document AI client
        self.client = documentai.DocumentProcessorServiceClient()

        self.processor_name = self.client.processor_path(
            self.project_id, self.location, self.processor_id
        )

    def process_document(self, file_path: str) -> OCRResult:

        with open(file_path, "rb") as f:
            document_bytes = f.read()

        # Detect MIME type
        mime_type = "application/pdf"
        if file_path.lower().endswith((".jpg", ".jpeg", ".png")):
            mime_type = "image/jpeg"

        raw_document = documentai.RawDocument(
            content=document_bytes,
            mime_type=mime_type
        )

        request = documentai.ProcessRequest(
            name=self.processor_name,
            raw_document=raw_document
        )

        result = self.client.process_document(request=request)
        document = result.document

        clean_entities = []
        for e in document.entities:
            clean_entities.append({
                "type": e.type_,
                "text": e.mention_text,
                "confidence": e.confidence,
                "page": e.page_anchor.page_refs[0].page if e.page_anchor.page_refs else None
            })

        # Convert pages to safe serializable structure
        clean_pages = []
        for p in document.pages:
            clean_pages.append({
                "page_number": p.page_number,
                "width": p.dimension.width,
                "height": p.dimension.height,
                # Optional: extract layout text anchors
                "tokens": len(p.tokens),
                "tables": len(p.tables),
                "paragraphs": len(p.paragraphs)
            })

        return OCRResult(
            text=document.text,
            pages=clean_pages,
            entities=clean_entities
        )

