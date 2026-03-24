from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import sqlite3
from typing import Optional

DB_PATH = "inventory.db"
app = FastAPI()

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

class StockUpdate(BaseModel):
    stock: int = Field(ge=0)

@app.get("/products/search")
def search_products(
    category: Optional[str] = None,
    stock_le: Optional[int] = None,
    stock_ge: Optional[int] = None,
):
    query = "SELECT * FROM products WHERE 1=1"
    params = []

    if category is not None:
        query += " AND category = ?"
        params.append(category)
    if stock_le is not None:
        query += " AND stock <= ?"
        params.append(stock_le)
    if stock_ge is not None:
        query += " AND stock >= ?"
        params.append(stock_ge)
    
    conn = get_db()
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.put("/products/{product_id}/stock")
def update_stock(product_id: int, body: StockUpdate):
    conn = get_db()
    result = conn.execute("UPDATE products SET stock = ? WHERE id = ?", (body.stock, product_id))
    if result.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Product not found")
    conn.commit()
    conn.close()
    return {"id": product_id, "stock": body.stock}