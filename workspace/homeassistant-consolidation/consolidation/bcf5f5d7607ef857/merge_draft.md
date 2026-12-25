---
title: "集成骨架与表单"
tags: [HomeAssistant]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: homeassistant
---

# 集成骨架与表单

把集成当成翻译员：一边听懂设备 API，一边把它的温度交给 HA。**domain** 是翻译员的固定名字；**配置条目（config entry）** 是用户添加的一台设备或一个账号；**实体（entity）** 是 HA 里能看到的一个功能或读数。

| 放在测试实例的 `custom_components/my_monitor/` | 责任 |
| --- | --- |
| `manifest.json` | domain 与目录名一致；描述名称、版本、依赖及连接类型；启用 `config_flow` |
| `config_flow.py` | 展示表单、测试连接、给设备稳定 ID，避免重复添加 |
| `__init__.py` | 每条配置建立运行对象，转发到对应平台；卸载时清理连接和监听 |
| `coordinator.py`、`sensor.py` | 共享刷新结果；把结果变成显示在 HA 的传感器 |

先在独立实验实例里用一个固定温度或模拟 API 验证流程，再接真机。Core 仓库开发可按官方教程准备 Dev Container，和线上 HA 运行环境不要混用。

表单顺序：填地址 → 测试连接 → 得到设备稳定 ID → 拒绝重复 → 生成配置条目。连接失败给出可理解的表单错误。区分 `entry.data` 的连接信息与 `entry.options` 的可选行为；掉线先重试，凭据失效应引导重新认证。用官方教程的本地化方案验证表单文案，不把 Core 仓库的构建流程当成自定义目录的安装流程。[官方入门教程](https://contributors.home-assistant.io/core/integrations/create/) · [Config Flow](https://contributors.home-assistant.io/core/integrations/config-flow/) · [Manifest](https://contributors.home-assistant.io/core/integrations/manifest/)
