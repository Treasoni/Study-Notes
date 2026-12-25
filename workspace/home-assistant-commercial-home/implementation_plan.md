---
title: "基于 Home Assistant 的商业化智能家居产品：落地部署计划"
tags:
  - Home-Assistant
  - 智能家居
  - 商业化
  - 部署
  - Docker
  - FastAPI
  - 3D可视化
created: 2026-12-25
updated: 2026-12-25
status: 已完成
source_project: home-assistant-commercial-home
type: study-note
---

# 基于 Home Assistant 的商业化智能家居产品：落地部署计划

> 目标：把[[homeassistant/home-assistant-commercial-home/基于 Home Assistant 的商业化智能家居产品可行性评估|可行性研究]]中的结论变成可执行的四步路线。
> 基线假设：一台 Linux 小主机或虚拟机（x86_64 / aarch64，2GB+ 内存，建议 4GB），家庭局域网。
> 如果你已有 HAOS 或现成 Home Assistant，直接从「阶段 1B」或「阶段 2」开始。

## 0. 先把目标和边界钉死

### 0.1 这个 MVP 是什么

**一句话：一个独立部署的 Web 外壳，用长期访问令牌连接 Home Assistant，提供"房间 + 设备 + 3D 户型"的简化控制界面，再通过 HA 内置的「网页」仪表盘嵌进 HA 侧边栏。**

它不替代 HA，不 fork HA，不打包第三方非商业集成。HA 继续负责设备接入、自动化和升级；外壳只负责“好看、好点、好演示”。

### 0.2 推荐部署拓扑

```text
家庭局域网（192.168.1.0/24）
├─ 小主机 192.168.1.10
│  ├─ Home Assistant Container（或 HAOS）：http://192.168.1.10:8123
│  └─ home-shell 容器：http://192.168.1.10:8080
│       ├─ 前端：简化看板 + 3D 户型（浏览器访问）
│       └─ 后端：持有 HA 长期访问令牌，调用 HA REST/WebSocket
└─ 浏览器（手机/平板/电脑）
   └─ HA 侧边栏「网页」仪表盘 iframe → http://192.168.1.10:8080
```

### 0.3 两条路线

| 路线 | 做什么 | 用时 | 适用场景 |
| --- | --- | --- | --- |
| A. 快速验证（不写代码） | HA + HACS + 一个开源 3D 卡片，先看 3D 能不能满足需求 | 半天 | 先验证效果和体验 |
| B. 产品 MVP（写外壳） | 自己的前端 + 后端 + 3D 页面，可闭源、可商业授权 | 3–4 周 | 真要往商业产品走 |

下面先按 B 写，A 穿插在阶段 3。

---

## 阶段 1：部署 Home Assistant（0.5–1 天）

### 1A. 开发/验证环境：Docker Compose 跑 HA Container

适合：先在一台 Linux 小主机上把全链路跑通。注意：**HA Container 没有 Supervisor，不能装 Add-on**；HACS 和第三方卡片仍可用。

目录建议：`/srv/smart-home/`

`docker-compose.yml`（先只放 HA）：

```yaml
services:
  homeassistant:
    container_name: homeassistant
    image: ghcr.io/home-assistant/home-assistant:stable
    restart: unless-stopped
    privileged: true
    network_mode: host
    volumes:
      - ./ha-config:/config
      - /etc/localtime:/etc/localtime:ro
      - /run/dbus:/run/dbus:ro
    environment:
      - TZ=Asia/Shanghai
```

启动并查看日志：

```bash
cd /srv/smart-home
docker compose up -d
docker compose logs -f homeassistant
```

浏览器打开 `http://192.168.1.10:8123`，按向导创建管理员账号，完成首次配置。

> macOS / Windows 的 Docker Desktop 不支持完整的 host 网络，只能用 `ports: "8123:8123"` 做 UI 开发，设备发现会受限。**真正部署请用 Linux 主机。**

### 1B. 面向交付的环境：HAOS（如果客户是小白）

1. 在 x86_64 小主机或虚拟机安装 HAOS 镜像（官方下载页的对应架构镜像）。
2. 首次启动后浏览器访问 `http://homeassistant.local:8123`（或主机 IP），完成向导。
3. 添加用户需要的集成；如需 HACS，在 HAOS 中按 HACS 文档安装（Add-on 形式）。
4. 在「设置 → 系统 → 网络」固定 IP，记下地址（如 `192.168.1.10`），后续都使用这个地址。

### 1C. 创建长期访问令牌

在 HA 界面：

1. 左下角用户头像 →「个人资料」→「安全」→「长期访问令牌」→「创建令牌」。
2. 名称写 `home-shell`，复制令牌（只显示一次），保存到密码管理器。
3. 在部署机上写入 `.env`（不要提交到 Git）：

```bash
cd /srv/smart-home
cat > .env <<'EOF'
HA_URL=http://192.168.1.10:8123
HA_TOKEN=这里粘贴长期访问令牌
EOF
chmod 600 .env
```

### 1D. 验收：确认 API 能通

```bash
source .env
curl -s -H "Authorization: Bearer $HA_TOKEN" "$HA_URL/api/"
# 期望：{"message":"API running."}
curl -s -H "Authorization: Bearer $HA_TOKEN" "$HA_URL/api/states" | head -c 500
# 期望：返回实体 JSON 数组
```

排障：
- 返回 401：令牌错误或复制时带了空格；
- 连接超时：检查 HA 容器是否在运行、IP 是否固定、主机防火墙是否放行 8123；
- 不要直接把 8123 端口暴露到公网。

---

## 阶段 2：部署最小外壳（2–4 天）

### 2.1 先定接口，不急着写 UI

后端只做三件事：

| 接口 | 作用 | 是否对外暴露 |
| --- | --- | --- |
| `GET /api/health` | 健康检查 | 是 |
| `GET /api/snapshot` | 返回经过整理的实体状态（房间、设备、状态） | 是 |
| `POST /api/actions/{action_id}` | 执行白名单里的动作（如开灯、回家模式） | 是 |
| HA API `/api/states`、`/api/services/...` | 读写 HA | **只由后端调用** |

**安全底线**：不要把任意 `/api/services/<domain>/<service>` 透传给前端；只允许配置文件里登记过的 `action_id` 和 `entity_id`。后端用长期令牌；前端永远拿不到令牌。

### 2.2 推荐目录结构

```text
/srv/smart-home/
├─ docker-compose.yml
├─ .env
├─ ha-config/                  # HA 配置（阶段 1）
├─ home-shell/
│  ├─ backend/
│  │  ├─ app/main.py
│  │  ├─ requirements.txt
│  │  └─ config.json           # 房间、设备、动作白名单
│  ├─ frontend/                # Vite + React/Svelte（或最小静态页）
│  │  ├─ package.json
│  │  └─ src/
│  └─ Dockerfile
└─ data/                       # 外壳自己的配置/日志（挂载到容器）
```

### 2.3 最小后端（FastAPI 骨架）

`backend/requirements.txt`：

```text
fastapi==0.115.*
uvicorn[standard]==0.32.*
httpx==0.27.*
```

`backend/app/main.py` 的核心逻辑（示意，按需补全）：

```python
import os
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles

HA_URL = os.environ["HA_URL"].rstrip("/")
HA_TOKEN = os.environ["HA_TOKEN"]
HEADERS = {"Authorization": f"Bearer {HA_TOKEN}"}

app = FastAPI()

@app.get("/api/health")
async def health():
    return {"ok": True}

@app.get("/api/snapshot")
async def snapshot():
    async with httpx.AsyncClient(timeout=5) as client:
        resp = await client.get(f"{HA_URL}/api/states", headers=HEADERS)
    resp.raise_for_status()
    # 示例：只返回白名单实体，实际按 config.json 过滤
    return [{"entity_id": s["entity_id"], "state": s["state"]}
            for s in resp.json() if s["entity_id"].startswith(("light.", "switch.", "climate."))]

@app.post("/api/actions/{action_id}")
async def action(action_id: str):
    # 示例：查白名单后调用 light.toggle；不要直接透传任意服务
    if action_id != "living_room_light":
        raise HTTPException(404, "unknown action")
    async with httpx.AsyncClient(timeout=5) as client:
        resp = await client.post(
            f"{HA_URL}/api/services/light/toggle",
            headers=HEADERS,
            json={"entity_id": "light.living_room"},
        )
    resp.raise_for_status()
    return {"ok": True}

# 生产：前端构建产物复制到 /app/static
# app.mount("/", StaticFiles(directory="/app/static", html=True), name="static")
```

> 说明：示例里的 `light.living_room` 只是占位，替换成你 HA 里的真实实体 ID。用「开发者工具 → 状态」查看。
> 第一阶段用 REST 轮询（每 2–5 秒）即可；需要实时状态时，后端再接 HA WebSocket `/api/websocket`，或使用官方 JS 客户端 `home-assistant-js-websocket`。

### 2.4 前端最小页面

先做三块，不要做全功能：

1. 顶部状态条：HA 是否连接、最后更新时间；
2. 设备卡片：灯 / 开关 / 空调，显示状态，点击调用 `POST /api/actions/...`；
3. 3D 占位区：先放一个占位图，验证布局，阶段 3 再接 3D。

前端可用 Vite + React/Svelte，构建产物由后端静态托管，减少一个容器和跨域问题。

### 2.5 构建镜像与 Compose 接入

`home-shell/Dockerfile`（多阶段构建，前后端一个镜像）：

```dockerfile
FROM node:22-alpine AS web
WORKDIR /web
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

FROM python:3.12-slim
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/ ./
COPY --from=web /web/dist /app/static
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

在阶段 1 的 `docker-compose.yml` 追加：

```yaml
  home-shell:
    build: ./home-shell
    container_name: home-shell
    restart: unless-stopped
    ports:
      - "8080:8000"
    environment:
      - HA_URL=${HA_URL}
      - HA_TOKEN=${HA_TOKEN}
    volumes:
      - ./data:/data
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://localhost:8000/api/health')"]
      interval: 30s
      timeout: 5s
      retries: 3
```

启动与验证：

```bash
cd /srv/smart-home
docker compose up -d --build
curl -s http://127.0.0.1:8080/api/health
curl -s http://127.0.0.1:8080/api/snapshot | head -c 500
```

### 2.6 阶段 2 验收

- [ ] 浏览器打开 `http://192.168.1.10:8080` 能看到设备列表与状态；
- [ ] 点「客厅灯」→ HA 里的灯实际变化，刷新页面状态一致；
- [ ] 前端源码/网络请求里搜不到 `HA_TOKEN`；
- [ ] `docker compose restart` 后外壳自动恢复；
- [ ] 停机后 HA 仍正常独立运行。

---

## 阶段 3：接入 3D 可视化（2–4 天）

### 3.1 路线 A：先用开源项目快速验证（半天）

适用：先看 3D 效果和交互能否满足，再决定自研。

1. 在测试 HA 装 HACS，选一个 MIT 项目（如 `neonplan3d`、`ha-house3d`、`ha-floorplan-3d`，按仓库 README 安装；不要选 GPL-3.0 项目做闭源商用）。
2. 按项目说明建一个 3D 户型，绑定一两个设备（客厅灯、空调）。
3. 在 HA 仪表盘加入该卡片，验证“点击 3D 设备 → 触发动作”。
4. 记录：模型怎么来、需要多少手工配置、手机端性能如何、许可证与素材是否允许商用。

如果只是验证，**不需要把开源 3D 嵌入外壳**；它可以作为阶段 3 的参考实现。若决定复用其代码，先保存 LICENSE 与素材来源。

### 3.2 路线 B：自研 3D 页面（推荐用于商业外壳）

**技术选型**：Three.js（或 `<model-viewer>`），输出静态资源，由 `home-shell` 后端托管。

**模型流程**：

1. 用 Sweet Home 3D / Blender 建户型，导出一个 GLB；
2. 模型里每个可点设备单独命名（如 `LivingRoom_Light`、`LivingRoom_AC`）；
3. 在 `config.json` 里做映射：

```json
{
  "model": "/models/home.glb",
  "markers": [
    { "mesh": "LivingRoom_Light", "entity_id": "light.living_room", "action_id": "living_room_light", "label": "客厅灯" },
    { "mesh": "LivingRoom_AC", "entity_id": "climate.living_room", "action_id": "living_room_ac", "label": "客厅空调" }
  ]
}
```

4. 前端用 `GLTFLoader` 加载 `/models/home.glb`，对 `markers[].mesh` 做 raycast 点击，调用 `POST /api/actions/{action_id}`；
5. 状态变化后用颜色/发光/图标覆盖层反馈（不要频繁重绘整个场景）。

**部署**：把 GLB 放到 `home-shell/backend/static/models/`，镜像构建后随容器发布；不需要新增服务。注意 GLB 大小（建议先控制在 10–20MB 内）、开启静态资源缓存、移动端尽量简化材质。

**许可证**：
- 自己建模或用 CC0/已授权素材，保存来源记录；
- 使用 MIT 项目代码时，保留其 LICENSE 与版权声明；
- 不要复制 HA Bridge 的 340 款模型或任何第三方模型库素材。

### 3.3 阶段 3 验收

- [ ] 3D 模型在电脑和手机浏览器都能加载，局域网首屏 < 3 秒；
- [ ] 点 3D 里的设备能控制真实设备，状态回流到卡片；
- [ ] 模型与映射关系改完只需替换 GLB / JSON，不需要改代码；
- [ ] 记录每个模型、贴图、字体的来源与授权；
- [ ] 如果试过开源项目，写下选它/不选它的理由。

---

## 阶段 4：嵌入 HA 与管理入口（1–2 天）

### 4.1 最小路线：HA 内置「网页」仪表盘

1. HA →「设置」→「仪表盘」→「添加仪表盘」；
2. 选择「网页」，标题填 `Home Shell`，URL 填 `http://192.168.1.10:8080`；
3. 保存后左侧栏出现入口，点开就是你的外壳。

注意：
- 这是浏览器 iframe，要求**浏览器能直接访问外壳地址**；
- 如果 HA 是 HTTPS，外壳也要 HTTPS，否则浏览器会拦截混合内容；
- 外壳如果加了登录页，iframe 里会要求登录。

### 4.2 面向 HAOS 的分发：Add-on + Ingress（后期再做）

当客户是 HAOS 且你希望“在 HA 侧栏里像原生应用一样打开”时，做 Add-on：

`config.yaml` 关键字段（示意）：

```yaml
name: Home Shell
version: "0.1.0"
slug: home_shell
description: Simplified control panel with 3D view
arch:
  - amd64
  - aarch64
startup: application
boot: auto
ingress: true
ingress_port: 8099
panel_icon: mdi:home
panel_title: Home Shell
options:
  ha_url: "http://homeassistant:8123"
  ha_token: ""
schema:
  ha_url: str
  ha_token: password
```

要点：
- 应用监听 `0.0.0.0:8099`（或 `ingress_port` 指定的端口）；
- 页面和接口都用**相对 URL**，否则 `/api/hassio_ingress/<token>/` 前缀会导致 404；
- HA 负责登录态，不用在 add-on 里再做一个登录页；
- 把 add-on 放进一个带 `repository.yaml` 的 Git 仓库，在 HA「加载项商店 → 仓库」里添加，方便后续更新；
- 令牌仍可由用户填写长期访问令牌；后续若改用 Supervisor 内部令牌，需按当前 HA 版本验证。

### 4.3 远程访问（先别做）

MVP 先只允许局域网访问。需要远程时，优先：

- Tailscale / WireGuard：把手机接入家庭网络，最安全；
- 或 HA 官方远程访问方案 / 反向代理 + HTTPS。

**不要**直接把 8123 和 8080 端口映射到公网；不要在防火墙放行全网访问；远程前给外壳加登录认证。

---

## 阶段 5：发布、更新与合规（贯穿全程，上线前 2–3 天）

### 5.1 版本与更新

- 镜像使用语义化版本标签（`home-shell:0.1.0`），不要用 `latest` 上线；
- 记录兼容矩阵：`home-shell 0.1.x ↔ HA 2026.12.x`；
- HA 每月首周三发稳定版，前一周 beta，通常每周补丁；每次 HA 升级先用测试环境跑一遍：
  1. 启动外壳 → `/api/health`；
  2. 读取快照 → 核对关键实体；
  3. 点 3D 设备 → 确认动作生效；
  4. 看 HA 日志和外壳日志有没有报错。
- 备好回滚：HA 更新前做备份；外壳保留上一个镜像标签。

### 5.2 商业前合规清单（摘自研究笔记）

- [ ] 只在需要分发 HA 本身（整机/镜像）时，附 Apache 2.0 许可证副本、NOTICE、修改标注；
- [ ] 产品名、Logo、宣传页不使用 Home Assistant 名称/Logo；不称官方；
- [ ] 不打包小米等“仅限非商业”的集成；
- [ ] 每个第三方卡片/3D 项目查 `LICENSE` 原文；MIT 保留版权声明；GPL 项目先咨询律师；
- [ ] 3D 模型、贴图、字体逐个确认可商用；
- [ ] 保存来源清单与许可证文本，上线前让律师看 EULA/隐私政策。

### 5.3 安全

- 长期访问令牌只存在后端环境变量或 Docker secret，不写进代码和前端；
- 前端只能调用白名单 `action_id`，不能任意代理 HA 服务；
- 外壳独立部署时加简单登录（至少 LAN 之外必须认证）；
- 日志里不要打印令牌和敏感实体；
- 定期轮换令牌；设备/主机重启后确认服务能自恢复。

---

## 时间表（约 4 周）

| 周 | 目标 | 交付物 | 验收 |
| --- | --- | --- | --- |
| 第 1 周 | HA + 最小外壳跑通 | Compose 文件、`home-shell` 镜像、设备卡片 | 能读状态、能控制灯 |
| 第 2 周 | 3D 页面 + HA 侧栏入口 | 自研 3D 页面或选定的 MIT 项目、网页仪表盘 | 点 3D 设备能控制 |
| 第 3 周 | 打包与分发 | Docker 镜像 / Add-on 仓库、版本标签、健康检查 | 另一台机器可一键起 |
| 第 4 周 | 测试与合规 | 兼容矩阵、回滚步骤、许可证清单、EULA 草稿 | 验收清单全部打勾 |

## 今天就能做的 4 件事

1. 确认你要部署在哪台机器：Linux 小主机 / NAS / 现有 HAOS；固定它的局域网 IP。
2. 起一个 HA Container 或打开现有 HA，创建长期访问令牌，用 `curl $HA_URL/api/` 验证。
3. 建 `/srv/smart-home`，按阶段 1 的 Compose 启动 HA，再按阶段 2 写一个只返回 `/api/health` 和 `/api/snapshot` 的最小后端。
4. 在 HA 里先装一个 MIT 的 3D 项目（如 neonplan3d）试玩半天，记录体验，再决定自研还是复用。

> 备注：本计划中的镜像标签、3D 项目安装方式与 Add-on 字段以实际版本官方 README 为准；涉及 GPL、品牌、EULA 的判断请让律师复核。
