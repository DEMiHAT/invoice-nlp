from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os
from uuid import uuid4
import traceback   # 👈 add this

from app.services.ocr_service import OCRService
from app.nlp.postprocess import NLPProcessor   # make sure this file exists

router = APIRouter()

ocr_service = OCRService()
nlp_processor = NLPProcessor()

UPLOAD_DIR = "tmp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/extract")
async def extract_invoice(file: UploadFile = File(...)):
    allowed_types = ["application/pdf", "image/jpeg", "image/png"]

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type '{file.content_type}'. Upload PDF or Image."
        )

    file_id = str(uuid4())
    extension = file.filename.split(".")[-1]
    saved_path = f"{UPLOAD_DIR}/{file_id}.{extension}"

    try:
        with open(saved_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"File save error: {str(e)}")

    # Step 1: OCR
    try:
        ocr_result = ocr_service.process_document(saved_path)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"OCR failed: {str(e)}")

    # Step 2: NLP
    try:
        final_data = nlp_processor.process(ocr_result.model_dump())
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"NLP processing failed: {str(e)}")

    return {
        "file_id": file_id,
        "filename": file.filename,
        "mime_type": file.content_type,

        # OCR Output
        "ocr_text": ocr_result.text,
        "entities": ocr_result.entities,
        "pages": ocr_result.pages,

        # NLP Final Output
        "nlp_output": final_data
    }

