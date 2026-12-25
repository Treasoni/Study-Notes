"""Home Assistant REST 客户端（v0 只实现最小读写）。"""

import os

import httpx


class HAClient:
    def __init__(self, base_url: str | None = None, token: str | None = None):
        self.base_url = (base_url or os.environ.get("HA_URL", "")).rstrip("/")
        self.token = token or os.environ.get("HA_TOKEN", "")

    @property
    def configured(self) -> bool:
        return bool(self.base_url and self.token)

    def _headers(self) -> dict:
        return {"Authorization": f"Bearer {self.token}"}

    async def get_states(self) -> list:
        if not self.configured:
            raise RuntimeError("HA_URL / HA_TOKEN 未配置")
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(f"{self.base_url}/api/states", headers=self._headers())
            resp.raise_for_status()
            return resp.json()

    async def call_service(self, domain: str, service: str, data: dict) -> None:
        if not self.configured:
            raise RuntimeError("HA_URL / HA_TOKEN 未配置")
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.post(
                f"{self.base_url}/api/services/{domain}/{service}",
                headers=self._headers(),
                json=data,
            )
            resp.raise_for_status()
