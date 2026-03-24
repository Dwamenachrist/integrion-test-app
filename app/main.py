"""Simple FastAPI app — with new order processing endpoints."""
from typing import List

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.orders import apply_bulk_discount, calculate_order_total, get_most_expensive
from app.utils import calculate_discount, slugify

app = FastAPI(title="Integrion Test App")


class OrderRequest(BaseModel):
    prices: List[float]
    discount_threshold: int = 5
    discount_percent: float = 10.0


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/discount")
def get_discount(price: float, percent: float):
    try:
        result = calculate_discount(price, percent)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"original": price, "discounted": result}


@app.get("/slug")
def get_slug(text: str):
    return {"slug": slugify(text)}


@app.post("/order/total")
def order_total(req: OrderRequest):
    """Calculate total for an order, applying bulk discount if applicable."""
    discounted = apply_bulk_discount(req.prices, req.discount_threshold, req.discount_percent)
    total = calculate_order_total(discounted)
    most_exp = get_most_expensive(req.prices)
    return {"total": total, "most_expensive": most_exp}
