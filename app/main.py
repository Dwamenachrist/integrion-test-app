"""Simple FastAPI app — baseline (main branch)."""
from fastapi import FastAPI, HTTPException

from app.utils import calculate_discount, slugify

app = FastAPI(title="Integrion Test App")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/discount")
def get_discount(price: float, percent: float):
    """Apply a discount to a price."""
    try:
        result = calculate_discount(price, percent)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {"original": price, "discounted": result}


@app.get("/slug")
def get_slug(text: str):
    """Convert text to a URL slug."""
    return {"slug": slugify(text)}
