from app.ai.llm import extract_with_llm
from app.ai.categorizer import predict_category_semantic

async def process_receipt_pipeline(ocr_markdown: str):

    extracted_data = await extract_with_llm(ocr_markdown)
    
    merchant = extracted_data.get("merchant")
    
    category_info = predict_category_semantic(
        merchant if merchant else "Unknown", 
        ocr_markdown
    )
    
    return {
        "merchant": merchant,
        "date": extracted_data.get("date"),
        "total": extracted_data.get("total"),
        "category": category_info["category"],
        "confidence": category_info["confidence"],
        "items": [], #Optional for now
        "raw_lines": [ocr_markdown]
    }