---
title: "从零开发 Home Assistant 自定义集成"
tags:
  - HomeAssistant
  - 集成开发
  - 学习笔记
  - MOC
created: 2026-08-08
updated: 2026-12-25
status: 完成
source_project: home-assistant-integration
type: study-note
---

# Home Assistant 03 自定义集成开发

**目标：在测试实例里写出一个能从界面添加的温度传感器。** 先跑通添加、读数和卸载，再做分发；如果只是想接一台现成设备，还不需要写集成。

## 从一个传感器开始：骨架和配置表单

把集成当成翻译员：一边听懂设备 API，一边把它的温度交给 HA。**domain** 是翻译员的固定名字；**配置条目（config entry）** 是用户添加的一台设备或一个账号；**实体（entity）** 是 HA 里能看到的一个功能或读数。

| 放在测试实例的 `custom_components/my_monitor/` | 责任 |
| --- | --- |
| `manifest.json` | domain 与目录名一致；描述名称、版本、依赖及连接类型；启用 `config_flow` |
| `config_flow.py` | 展示表单、测试连接、给设备稳定 ID，避免重复添加 |
| `__init__.py` | 每条配置建立运行对象，转发到对应平台；卸载时清理连接和监听 |
| `coordinator.py`、`sensor.py` | 共享刷新结果；把结果变成显示在 HA 的传感器 |

先在独立实验实例里用一个固定温度或模拟 API 验证流程，再接真机。Core 仓库开发可按官方教程准备 Dev Container，和线上 HA 运行环境不要混用。

表单顺序：填地址 → 测试连接 → 得到设备稳定 ID → 拒绝重复 → 生成配置条目。连接失败给出可理解的表单错误。区分 `entry.data` 的连接信息与 `entry.options` 的可选行为；掉线先重试，凭据失效应引导重新认证。用官方教程的本地化方案验证表单文案，不把 Core 仓库的构建流程当成自定义目录的安装流程。[官方入门教程](https://contributors.home-assistant.io/core/integrations/create/) · [Config Flow](https://contributors.home-assistant.io/core/integrations/config-flow/) · [Manifest](https://contributors.home-assistant.io/core/integrations/manifest/)

## 共享刷新、测试与分发

多个实体读同一台设备时，用 **DataUpdateCoordinator** 像值班员一样集中取数，而不是每个实体各请求一次。一次读回温湿度，实体属性只是从缓存取值；网络错误不伪造为 0。

### 动手实践（新手可跳过）

1. `async_setup_entry` 建好客户端和协调器，先 `await coordinator.async_config_entry_first_refresh()`，把协调器放入 `entry.runtime_data`，再等待 `async_forward_entry_setups` 加载平台。循环中不直接调用阻塞 I/O。
2. 传感器读取共享数据，使用稳定的 `unique_id` 与 `device_info` 关联设备；失败时区分网络暂时不可达与授权失效。卸载时检查平台、监听和连接是否被清理。
3. 用 pytest 在测试环境验证「表单成功和失败」「重复设备」「首刷失败重试」「刷新后实体状态」「卸载后无残留」。禁止对真实家居或真实账户运行单元测试。日志及错误样本去除令牌、地址和设备标识。
4. 最后做社区分发：仓库内用正确的目录结构与 `hacs.json`，检查 manifest 和版本，做 hassfest 与 HACS 校验，打一个明确版本，并在干净实例实测安装、升级和卸载。通过校验不代表自动获得收录。

[数据获取](https://contributors.home-assistant.io/core/integrations/fetching-data/) · [配置条目生命周期](https://contributors.home-assistant.io/core/integrations/config-entries/) · [HACS 发布要求](https://www.hacs.xyz/docs/publish/integration/)

## 快速自检

模拟设备断网：现有实体应变为不可用或由集成按正确语义处理，不应显示人为捏造的 0°C。恢复连接后应能重新读到温度。

## 深入查原文

[开发教程起点](../../../../homeassistant/ha-integration/01_%E8%AE%A4%E8%AF%86HomeAssistant%E8%87%AA%E5%AE%9A%E4%B9%89%E9%9B%86%E6%88%90.md) · [配置流代码](../../../../homeassistant/ha-integration/04_ConfigFlow%E9%85%8D%E7%BD%AE%E6%B5%81%E7%A8%8B.md) · [协调器示例](../../../../homeassistant/ha-integration/06_DataUpdateCoordinator%E6%95%B0%E6%8D%AE%E8%BD%AE%E8%AF%A2.md)
