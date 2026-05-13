from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException
)

import shutil
import os

from app.ocr.engine import (
    extract_text_from_image
)

from app.services.receipt_parser import (
    process_receipt_pipeline
)

from app.schemas.receipt import (
    ReceiptResponse
)

router = APIRouter(
    prefix="/receipts",
    tags=["Receipts"]
)


@router.post(
    "/upload", 
    response_model=ReceiptResponse
    )
async def upload_receipt(file: UploadFile = File(...)):

    if not file.content_type.startswith(
        "image/"
    ):
        raise HTTPException(
            status_code=400,
            detail="Only image files are allowed"
        )

    temp_dir = "temp"

    os.makedirs(
        temp_dir,
        exist_ok=True
    )

    file_path = os.path.join(
        temp_dir,
        file.filename
    )

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )
    try:
        # 1. OCR
        ocr_markdown = extract_text_from_image(file_path)

        # 2. LLM + Semantic Search Pipeline
        result = await process_receipt_pipeline(ocr_markdown)

        return result
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)