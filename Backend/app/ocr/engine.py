from docling.document_converter import DocumentConverter

ocr_engine = DocumentConverter()

def extract_text_from_image(image_path: str) -> str:
    result = ocr_engine.convert(image_path)

    return result.document.export_to_markdown()