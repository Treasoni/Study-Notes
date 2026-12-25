"""Home Shell 后端入口（v0 骨架）。

边界：
- 令牌只存在后端；
- 只返回 config 白名单内的实体；
- 只执行 config 白名单内的动作。
"""

import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

from .config import load_config
from .ha_client import HAClient

VERSION = "0.1.0"
app = FastAPI(title="Home Shell", version=VERSION)
ha = HAClient()


@app.get("/api/health")
async def health() -> dict:
    return {"ok": True, "version": VERSION, "ha_configured": ha.configured}


@app.get("/api/snapshot")
async def snapshot() -> dict:
    config = load_config()
    allowed = {entity["entity_id"] for entity in config.get("entities", [])}
    if not allowed:
        return {"entities": []}
    try:
        states = await ha.get_states()
    except Exception as exc:  # noqa: BLE001 - 骨架阶段统一转成 503
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    entities = [
        {
            "entity_id": state["entity_id"],
            "state": state["state"],
            "attributes": state.get("attributes", {}),
        }
        for state in states
        if state["entity_id"] in allowed
    ]
    return {"entities": entities}


@app.post("/api/actions/{action_id}")
async def run_action(action_id: str) -> dict:
    config = load_config()
    action = next(
        (item for item in config.get("actions", []) if item.get("id") == action_id),
        None,
    )
    if action is None:
        raise HTTPException(status_code=404, detail="unknown action")
    try:
        await ha.call_service(
            action["domain"],
            action["service"],
            {"entity_id": action["entity_id"]},
        )
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    return {"ok": True}


_static_dir = Path(os.environ.get("STATIC_DIR", "/app/static"))
if _static_dir.is_dir():
    app.mount("/", StaticFiles(directory=str(_static_dir), html=True), name="static")
