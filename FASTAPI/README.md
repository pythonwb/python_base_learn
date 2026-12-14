## Toutiao Backend

This project is managed with [uv](https://docs.astral.sh/uv/).

### Setup

```powershell
uv sync
```

### Run

```powershell
uv run --directory toutiao_backend uvicorn main:app --reload
```

### Run the entry file directly

```powershell
uv run python toutiao_backend/main.py
```
