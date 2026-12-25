# 架构框架

## 1. 目标与非目标

**目标**
- 用最小系统验证"简化界面 + 3D 展示"能不能让家庭用户更容易控制设备；
- 保持外壳独立：不修改 HA 源码，不依赖 HA 内部前端组件；
- 为后续商业分发留出接口：白名单动作、配置与外部分离、可打包成镜像 / Add-on。

**非目标（v0 不做）**
- 不做多租户云端后台；
- 不做远程访问与公网暴露；
- 不做 HA 源码 fork；
- 不打包小米等"仅限非商业"集成；
- 30 天内不做自动升级 HA。

## 2. 组件与边界

```text
┌──────────────────────────── frontend（浏览器） ────────────────────────────┐
│ 房间看板 │ 设备卡片 │ 3D 场景（阶段 3） │ 配置面板（后续）                    │
└──────────────────────────────────┬────────────────────────────────────────┘
                                   │ 只调用本机 /api/*，不保存 HA 令牌
┌──────────────────────────── home-shell backend（FastAPI） ────────────────┐
│ /api/health      健康检查                                                  │
│ /api/snapshot    按 config/home.json 过滤后的实体快照                      │
│ /api/actions/:id 白名单动作 → 映射为 HA service 调用                       │
│ config.py        读取 /data/config.json（或环境变量覆盖）                  │
│ ha_client.py     HA REST / WebSocket 客户端（阶段 1 只做 REST 只读）       │
└──────────────────────────────────┬────────────────────────────────────────┘
                                   │ Authorization: Bearer <长期访问令牌>
┌──────────────────────────── Home Assistant ───────────────────────────────┐
│ 设备接入 │ 自动化 │ 状态机 │ 官方 REST / WebSocket API                    │
└────────────────────────────────────────────────────────────────────────────┘
```

### 关键约束

1. **令牌只存在后端**：通过环境变量或 Docker secret 注入；前端任何请求都不带令牌。
2. **动作白名单**：`POST /api/actions/{action_id}` 只接受配置里登记的动作；不提供"任意 service 调用"的开放代理。
3. **读优先**：阶段 1 只读；阶段 2 才开放动作；阶段 3 再用 WebSocket 推送状态。
4. **可替换**：前端可先静态页后换框架；3D 可先占位后接 Three.js 或 MIT 开源项目；后端 API 形状保持不变。
5. **可分发**：独立 Docker 为主；HAOS Add-on 只是加一层 Ingress，不改业务逻辑。

## 3. 数据流

### 读状态

```text
浏览器 GET /api/snapshot
 → backend 读取 HA GET /api/states
 → 按 config/home.json 过滤 entity_id
 → 返回 {entities: [{entity_id, state, attributes}]}
```

### 控制设备

```text
浏览器 POST /api/actions/living_room_light
 → backend 查 config/home.json 找到 action 定义
 → 调用 HA POST /api/services/{domain}/{service}
 → 返回 {ok: true}，前端重新拉 /api/snapshot
```

### 嵌入 HA

```text
HA 侧边栏「网页」仪表盘
 → iframe 加载 http://<host>:8080
 → 浏览器直接访问 home-shell（不是 HA 代理）
```

后期改成 HAOS Add-on + Ingress 时，浏览器路径变成
`/api/hassio_ingress/<token>/`，由 HA 代理到应用；应用内所有资源必须用相对 URL。

## 4. 配置模型（v0 草案）

`config/home.json` 包含三块：

```json
{
  "rooms": [{ "id": "living_room", "name": "客厅" }],
  "entities": [
    { "entity_id": "light.living_room", "room": "living_room", "name": "客厅灯" }
  ],
  "actions": [
    { "id": "living_room_light", "entity_id": "light.living_room", "domain": "light", "service": "toggle" }
  ]
}
```

阶段 2 细化时增加校验（动作必须引用已有实体、服务必须在白名单内）；阶段 3 增加 3D 映射（`mesh` 名 → `entity_id` / `action_id`）。

## 5. 后续扩展点

- **状态实时化**：后端接 HA WebSocket `/api/websocket`，向前端推 SSE 或 WebSocket；
- **认证**：外壳独立访问时加简单登录；HAOS Ingress 下交给 HA；
- **3D**：前端静态资源 `/models/*.glb` + `config` 映射；
- **配置 UI**：从 JSON 编辑升级为页面选择实体；
- **打包**：Docker 镜像 → Add-on 仓库 → 可选的整机镜像；
- **商业**：授权校验放独立服务，不阻塞核心控制链路。
