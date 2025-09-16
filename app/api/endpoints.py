from typing import Dict
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.pdf_service import PDFService

router = APIRouter()
pdf_service = PDFService()


@router.post("/convert-pdf", response_model=Dict[str, str])
async def convert_pdf_to_markdown(file: UploadFile = File(...)):
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(
            status_code=400, detail="Only PDF files are allowed")

    file_content = await file.read()
    if not file_content:
        raise HTTPException(status_code=400, detail="Empty file")

    try:
        markdown_content = pdf_service.process_pdf(file_content)
        return {"markdown": markdown_content}
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Error processing PDF: {str(e)}") from e
