# Home Shell MVP 框架（v0 骨架）

> 这是"先搭骨架、再逐步填肉"的版本，不是可交付产品。每个文件只固定**边界与接口形状**，具体实现留到对应阶段细化。

## 一句话定位

**Home Assistant 负责设备接入与自动化；Home Shell 负责简化界面与 3D 展示。**

不 fork HA，不打包非商业集成，不对 HA 上游做假设；外壳可独立部署，也可后期做成 HAOS Add-on。

## 部署拓扑

```text
浏览器（手机 / 平板 / 电脑）
   │  打开 http://<host>:8080，或从 HA 侧边栏「网页」仪表盘进入
   ▼
home-shell 容器
   ├─ frontend/          静态页面（看板 + 3D 占位）
   ├─ backend/           FastAPI：健康检查、快照、白名单动作
   └─ 持有 HA 长期令牌 ──► HA REST / WebSocket（http://<host>:8123）
                              ▲
                              │
                        Home Assistant（Container 或 HAOS）
```

## 目录结构

```text
mvp-framework/
├─ README.md                     # 本文件：框架说明与下一步
├─ docker-compose.yml            # HA + home-shell 编排（骨架）
├─ .env.example                  # 环境变量样例（复制成 .env）
├─ .gitignore
├─ config/
│  └─ home.example.json          # 房间 / 设备 / 白名单动作示例
├─ docs/
│  ├─ architecture.md            # 分层、数据流、模块边界
│  └─ roadmap.md                 # 里程碑与验收（简版）
├─ home-shell/
│  ├─ Dockerfile                 # 单镜像：后端 + 静态前端
│  ├─ backend/
│  │  ├─ requirements.txt
│  │  └─ app/
│  │     ├─ main.py              # FastAPI 入口（占位接口）
│  │     ├─ config.py            # 读取 home.json
│  │     └─ ha_client.py         # HA REST 客户端（占位）
│  ├─ frontend/
│  │  ├─ index.html              # 占位页面
│  │  └─ src/main.js             # 调 /api/health 与 /api/snapshot
│  └─ addon/
│     ├─ config.yaml             # HAOS Ingress Add-on 占位
│     ├─ Dockerfile              # Add-on 构建占位
│     └─ run.sh                  # Add-on 启动占位
└─ data/                         # 运行时配置/日志（已 gitignore）
```

## 分层与职责

| 层 | 负责什么 | 不负责什么 | 将来细化位置 |
| --- | --- | --- | --- |
| `frontend/` | 看板、房间、3D 场景、动作交互 | 不保存令牌、不直接访问 HA | 阶段 2–3：换 Vite/React 或 Svelte，接 Three.js |
| `backend/` | 持有令牌、代理 HA 读写、白名单动作、配置加载 | 不做任意 HA 服务透传 | 阶段 2：补 `/api/snapshot`、`/api/actions`、错误处理 |
| `config/` | 房间、实体、动作的白名单映射 | 不写代码 | 阶段 2–3：可迁移到 SQLite/JSON 导入导出 |
| `home-shell/addon/` | HAOS 下 Ingress 打包 | 不影响独立 Docker 部署 | 阶段 4：补全 repository 与 ingress 细节 |
| `docker-compose.yml` | 本地/小主机一键起 HA + 外壳 | 不负责远程访问与 TLS | 阶段 4：按需加反向代理 |
| `docs/` | 架构与里程碑 | — | 随阶段更新 |

## 快速开始（骨架阶段）

> 前提：Linux 主机、已安装 Docker / Docker Compose；HA 已经能用（或先用本 Compose 起一个空的 HA）。

```bash
cd workspace/home-assistant-commercial-home/mvp-framework
cp .env.example .env
# 编辑 .env：填 HA_URL 与 HA_TOKEN（HA 个人资料 → 安全 → 长期访问令牌）
docker compose up -d --build
curl http://127.0.0.1:8080/api/health
# 期望：{"ok":true,"version":"0.1.0"}
```

首次启动 HA 后打开 `http://<host>:8123` 完成向导；再创建长期令牌写入 `.env`。

## 当前骨架里刻意留下的 TODO

- [ ] `backend/app/ha_client.py`：读 `HA_URL`/`HA_TOKEN`，实现 `get_states()` 与 `call_service()` 的真实调用；
- [ ] `backend/app/main.py`：`/api/snapshot` 按 `config/home.json` 过滤实体，`/api/actions/{action_id}` 只执行白名单动作；
- [ ] `frontend/`：从占位页升级为真正的看板；阶段 3 加 Three.js 3D；
- [ ] `config/`：确定配置格式并做校验；
- [ ] `home-shell/addon/`：确认 Ingress 端口、相对 URL 与构建方式；
- [ ] `docker-compose.yml`：按实际主机系统选择 `host` 网络或端口映射。

## 下一步怎么用这份框架

1. 先看 `docs/architecture.md`，确认边界没有问题；
2. 按 `docs/roadmap.md` 的第 1 阶段填 `ha_client.py`（只读状态）；
3. 跑通 `/api/snapshot` 后再做前端；
4. 每个阶段只改一个目录，不要把 3D、Add-on、收费逻辑一次性塞进来。
