from pydantic import BaseModel


class ReceiptItem(
    BaseModel
):
    name: str
    qty: int
    price: float


class ReceiptResponse(
    BaseModel
):
    merchant: str | None
    date: str | None
    total: float | None
    category: str
    confidence: float
    items: list[ReceiptItem]
    raw_lines: list[str]