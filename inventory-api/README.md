# inventory-api

sqlite3 기반 재고관리 REST API (FastAPI)

## 실행 방법

```bash
# 의존성 설치
uv sync

# DB 초기화 (최초 1회)
sqlite3 inventory.db ".read init_db.sql"   # Windows
sqlite3 inventory.db < init_db.sql         # Mac

# 서버 실행
uv run uvicorn main:app --reload
```

## API

| Method | Endpoint | 설명 |
|---|---|---|
| GET | `/products/search` | 상품 검색 |
| PUT | `/products/{id}/stock` | 재고 업데이트 |

자세한 내용은 루트의 [README.md](../README.md)를 참고하세요.
