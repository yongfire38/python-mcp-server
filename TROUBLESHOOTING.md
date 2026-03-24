# 트러블슈팅 기록

이 문서는 프로젝트 구축 과정에서 발생한 문제와 해결 방법을 기록한 것입니다.

---

## 1. init_db.sql 오타로 인한 Parse Error

**증상**
```
Parse error near line 1: near "CRERATE": syntax error
```

**원인**
`init_db.sql` 1번 줄에 `CREATE` → `CRERATE` 오타

**해결**
`init_db.sql` 1번 줄 수정:
```sql
-- 수정 전
CRERATE TABLE IF NOT EXISTS products (

-- 수정 후
CREATE TABLE IF NOT EXISTS products (
```

---

## 2. main.py 버그 3종

**증상**
`/products/search` 호출 시 `null` 반환

**원인**
작성 단계에서 발생한 버그 3가지:

| 위치 | 문제 | 수정 |
|---|---|---|
| 1번 줄 | `from calendar import c` 불필요한 import | 삭제 |
| 28~34번 줄 | 변수명 `query`를 `sql`로 잘못 참조 | `sql` → `query` 로 통일 |
| 39번 줄 | `return` 문 없음 | `return [dict(row) for row in rows]` 추가 |

---

## 3. pydantic 버전 충돌

**증상**
```
TypeError: union_schema() got an unexpected keyword argument 'strict'
```

**원인**
아나콘다 base 환경의 pydantic 버전이 낮아 mcp 패키지와 충돌

**해결**
```bash
pip install --upgrade pydantic pydantic-core
```

> 참고: 이 문제를 근본적으로 해결하려면 base 환경 대신 별도 가상환경(conda 또는 uv)을 사용하는 것이 좋습니다.

---

## 4. MCP Inspector에서 Connection Error

**증상**
`mcp dev server.py` 실행 후 Inspector UI에서 Connect 클릭 시:
```
Connection Error - Check if your MCP server is running and proxy token is correct
```

**원인 1: server.py에 `mcp.run()` 누락**
server.py 하단에 진입점이 없으면 서버가 실제로 기동되지 않음

**해결**
```python
if __name__ == "__main__":
    mcp.run(transport="stdio")
```

**원인 2: Inspector UI의 Command가 `uv` 기본값으로 설정되어 있음**
MCP Inspector UI는 uv 사용자 기준으로 pre-fill 되어 있어, pip/conda 환경에서는 직접 수정 필요

**해결**
Inspector UI 좌측 패널에서:
- Command: `uv` → `python`
- Arguments: `run --with mcp mcp run server.py` → `server.py`

---

## 5. server.py에서 `'str' object is not callable` 오류

**증상**
```
Error executing tool search_products: 'str' object is not callable
```

**원인**
`httpx`의 `response.text`는 프로퍼티(속성)인데 메서드처럼 `()` 를 붙여 호출

**해결**
```python
# 수정 전
return response.text()

# 수정 후
return response.text
```

---

## 6. `mcp` 명령어를 찾을 수 없음 (uv 환경)

**증상**
```
'mcp'은(는) 내부 또는 외부 명령, 실행할 수 있는 프로그램, 또는 배치 파일이 아닙니다.
```

**원인**
`uv add`는 패키지를 프로젝트 내 `.venv`에 설치하므로 `mcp` 명령이 시스템 PATH에 없음

**해결**
`uv run`을 앞에 붙여 실행:
```bash
uv run mcp dev server.py
```

---

## 7. MCP 클라이언트 연결 시 `spawn uv ENOENT`

**증상**
```
error: spawn uv ENOENT
```

**원인**
MCP 클라이언트(Claude Desktop 등)가 uv 실행 파일의 위치를 모름 (conda 환경 PATH 미인식)

**해결**
`mcp_settings.json` 에서 uv 대신 `.venv` 내 python 전체 경로를 직접 지정:
```json
"inventory": {
  "command": "C:\\{프로젝트경로}\\my-mcp-server\\.venv\\Scripts\\python.exe",
  "args": ["C:\\{프로젝트경로}\\my-mcp-server\\server.py"]
}
```

---

## 참고: pip vs uv vs conda

| 항목 | pip + venv | uv | conda |
|---|---|---|---|
| 속도 | 보통 | 매우 빠름 (Rust 기반) | 보통 |
| 파이썬 설치 | 별도 필요 | 자체 관리 가능 | 번들 포함 |
| MCP 기본 지원 | 수동 설정 필요 | 공식 표준 | 수동 설정 필요 |
| 데이터사이언스 | 약함 | 보통 | 강함 |

MCP 공식 툴체인은 uv를 표준으로 채택. Inspector UI 기본값도 uv 기준이므로 신규 프로젝트는 uv 사용을 권장.
