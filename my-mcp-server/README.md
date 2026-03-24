# my-mcp-server

inventory-api를 AI 클라이언트에 연결하는 MCP 서버

## 실행 방법

```bash
# 의존성 설치
uv sync

# Inspector로 테스트
uv run mcp dev server.py
```

## MCP Tools

| Tool | 설명 |
|---|---|
| `search_products` | 카테고리, 재고 상한/하한으로 상품 검색 |
| `update_stock` | 상품 재고 수량 업데이트 |

> inventory-api가 `http://localhost:8000` 에서 실행 중이어야 합니다.

자세한 내용은 루트의 [README.md](../README.md)를 참고하세요.
