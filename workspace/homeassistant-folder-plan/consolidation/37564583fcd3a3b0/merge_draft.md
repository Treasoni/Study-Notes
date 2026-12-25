---
title: "从一个传感器开始：骨架和配置表单"
tags:
  - 智能家居/HomeAssistant
created: 2026-12-25
updated: 2026-12-25
type: study-note
---

# 从一个传感器开始：骨架和配置表单

把集成想成设备与 HA 的翻译员。**domain** 是集成的固定标识，**配置条目（config entry）**记录一个设备或账号的接入方式，**实体**则是界面里可见的一项功能或读数。先在独立测试实例接一个模拟温度传感器，不碰真实设备。

| `custom_components/my_monitor/` | 先做什么 |
| --- | --- |
| `manifest.json` | 让目录名与 domain 一致，记录版本和依赖；从界面添加的练习启用 `config_flow` |
| `config_flow.py` | 收地址、试连接、取设备稳定 ID、查重复；失败留在表单并显示可理解的错误 |
| `strings.json` / 翻译文件 | 把字段提示、错误键和表单显示文案与逻辑分开 |
| `__init__.py` | 按配置条目创建运行对象，加载对应平台；卸载释放监听和连接 |
| `coordinator.py` / `sensor.py` | 用一次共享刷新取得数据，再把读数暴露成可见实体 |

### 走通一次配置流

表单先显示，提交后才试连接。取到稳定 ID 后检查是否已经添加，成功才创建配置条目。用两个失败例子验收：输错地址时提示连接失败，不创建条目；重复添加同一设备时不建重复实体。把连接所需字段与可改偏好分别考虑，前者属于 `entry.data`，后者用 `entry.options`。更换地址和凭据重新授权不要混成同一个流程。

设备暂时离线时让设置可重试（`ConfigEntryNotReady`）；凭据失效时走重新认证（`ConfigEntryAuthFailed`），不靠重复请求解决。选用 HA Core 的 Dev Container 做框架级开发时，与安装到测试实例的自定义目录区分，不在生产实例反复试错。

[开发入门](https://contributors.home-assistant.io/core/integrations/create/) · [配置流](https://contributors.home-assistant.io/core/integrations/config-flow/) · [Manifest](https://contributors.home-assistant.io/core/integrations/manifest/)
