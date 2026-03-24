# Python MCP Server 예제

FastAPI로 만든 재고관리 REST API에 MCP 서버를 연결하는 예제입니다.

## 구성

```
python-mcp-server/
├── inventory-api/   # FastAPI 재고관리 REST API (sqlite3)
└── my-mcp-server/   # MCP 서버 (inventory-api를 AI 클라이언트에 연결)
```

---

## 사전 준비

- Python 3.12 이상
- [uv](https://docs.astral.sh/uv/) - 패키지 관리자
- sqlite3 (Windows는 별도 설치 필요, Mac은 기본 내장)

### uv 설치

```bash
pip install uv
```

### sqlite3 설치 (Windows만 해당)

1. [SQLite 공식 다운로드](https://www.sqlite.org/download.html) 에서 `sqlite-tools-win` 다운로드
2. 압축 해제 후 원하는 경로에 저장 (예: `C:\tools\sqlite`)
3. 해당 세션에서 PATH 추가:
   ```powershell
   $env:PATH += ";C:\tools\sqlite"
   ```

---

## Part 1. inventory-api 실행

### 1. 프로젝트 이동 및 의존성 설치

```bash
cd inventory-api
uv sync
```

### 2. DB 초기화

**Windows:**
```bash
sqlite3 inventory.db ".read init_db.sql"
```

**Mac:**
```bash
sqlite3 inventory.db < init_db.sql
```

### 3. 서버 실행

```bash
uv run uvicorn main:app --reload
```

서버가 정상 기동되면:
```
INFO: Uvicorn running on http://127.0.0.1:8000
```

### 4. 동작 확인

**Windows:**
```bash
curl.exe http://127.0.0.1:8000/products/search
```

**Mac:**
```bash
curl http://127.0.0.1:8000/products/search
```

다음과 같이 응답이 오면 정상:
```json
[
  {"id": 1, "name": "사과", "category": "식품", "stock": 5},
  {"id": 2, "name": "바나나", "category": "식품", "stock": 32},
  ...
]
```

> inventory-api는 MCP 서버가 참조하므로 계속 실행 상태를 유지해야 합니다.

---

## Part 2. MCP 서버 실행

새 터미널을 열어 진행합니다.

### 1. 프로젝트 이동 및 의존성 설치

```bash
cd my-mcp-server
uv sync
```

### 2. Inspector로 테스트

```bash
uv run mcp dev server.py
```

브라우저에서 Inspector UI가 열리면:
- Transport Type: `STDIO`
- Command: `python`
- Arguments: `server.py`

으로 설정 후 Connect.

상단 **Tools** 탭에서 `search_products`, `update_stock` 을 직접 호출해볼 수 있습니다.

---

## Part 3. MCP 클라이언트 연결

Claude Desktop 등 MCP 클라이언트의 설정 파일에 아래 내용을 추가합니다.

```json
{
  "mcpServers": {
    "inventory": {
      "command": "{프로젝트 절대경로}/my-mcp-server/.venv/Scripts/python.exe",
      "args": ["{프로젝트 절대경로}/my-mcp-server/server.py"]
    }
  }
}
```

> Windows 경로는 역슬래시를 이중으로 써야 합니다: `C:\\workspace-test\\...`
>
> Mac/Linux는 `.venv/Scripts/python.exe` 대신 `.venv/bin/python` 을 사용합니다.

---

## API 목록

### inventory-api

| Method | Endpoint | 설명 |
|---|---|---|
| GET | `/products/search` | 상품 검색 (category, stock_le, stock_ge 파라미터 지원) |
| PUT | `/products/{id}/stock` | 재고 수량 업데이트 |

### MCP Tools

| Tool | 설명 |
|---|---|
| `search_products` | 카테고리, 재고 상한/하한으로 상품 검색 |
| `update_stock` | 상품 재고 수량 업데이트 |

---

## 트러블슈팅

[TROUBLESHOOTING.md](./TROUBLESHOOTING.md) 를 참고하세요.
