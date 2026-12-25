// 最小占位前端：只验证 /api/health 与 /api/snapshot 的连通性。
// 阶段 2 再替换为正式看板（Vite + React/Svelte）；阶段 3 接 3D。

const statusEl = document.querySelector("#status");
const cardsEl = document.querySelector("#cards");

async function load() {
  try {
    const health = await fetch("./api/health").then((r) => r.json());
    statusEl.textContent = `API ${health.version} · HA ${health.ha_configured ? "已配置" : "未配置"}`;

    const snapshot = await fetch("./api/snapshot").then((r) => r.json());
    cardsEl.innerHTML = "";
    for (const entity of snapshot.entities ?? []) {
      const card = document.createElement("div");
      card.className = "card";
      card.innerHTML = `<h2>${entity.entity_id}</h2><div class="state">${entity.state}</div>`;
      cardsEl.appendChild(card);
    }
    if (!snapshot.entities?.length) {
      cardsEl.innerHTML = `<div class="placeholder">暂无白名单实体：先填 config/home.example.json</div>`;
    }
  } catch (error) {
    statusEl.textContent = `连接失败：${error.message}`;
  }
}

load();
