---
title: "AI 行为边界和持续维护"
tags: [HomeAssistant]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: homeassistant
---

# AI 行为边界和持续维护

用固定工具把自然语言变成受控请求。例如「客厅暗一点」→ 解析出唯一允许的灯 → 限幅亮度 → 调用 HA action → 查询状态复核。映射不唯一时追问；遇到超时不宣称执行成功。

| 环节 | 约束 |
| --- | --- |
| 输入与解析 | 模型只返回约定结构；固定动作、实体与参数范围，不接收任意 URL、脚本或自由文本命令 |
| 执行 | 先开放读状态或一盏测试灯，不暴露门锁、警报、加热等高影响设备；令牌和 API Key 只在服务端受控保存 |
| 验证与重试 | 把请求通过、HA 接受、设备状态更新分开；设备超时要提示不确定，不盲目重试 |
| 运维和复制 | 模型不可用时手动开关和普通自动化仍能用；版本、成本和延迟单独复测；每个部署独立生成凭据和权限 |

在测试环境中用 HA 的 `POST /api/services/<domain>/<service>` 调用动作；写 `/api/states/…` 只是改变 HA 中看到的状态，不等于真实设备被控制。FastAPI / DeepSeek 和旧章节延迟数据都是案例实现，不绑定为唯一方案。[官方 REST API](https://contributors.home-assistant.io/core/internals/rest-api/)
