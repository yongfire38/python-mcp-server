import httpx
from mcp.server.fastmcp import FastMCP

API_BASE = "http://localhost:8000"

mcp = FastMCP("재고관리 MCP 서버")

@mcp.tool()
def search_products(
    category: str | None = None,
    max_stock: int | None = None,
    min_stock: int | None = None,
):
    """
    재고관리 시스템의 상품을 검색한다.
    카테고리, 재고 수의 상한, 하한을 지정할 수 있다.
    """
    
    params = {}
    if category:
        params["category"] = category
    if max_stock:
        params["stock_le"] = max_stock
    if min_stock:
        params["stock_ge"] = min_stock
    response = httpx.get(f"{API_BASE}/products/search", params=params)
    return response.text

@mcp.tool()
def update_stock(product_id: int, new_stock: int) -> str:
    """
    재고관리 시스템의 상품 재고를 업데이트한다.
    """
    response = httpx.put(
        f"{API_BASE}/products/{product_id}/stock", 
        json={"stock": new_stock},
    )
    return response.text

if __name__ == "__main__":
    mcp.run(transport="stdio")