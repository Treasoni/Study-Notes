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

## 共享刷新、测试与分发

用 **DataUpdateCoordinator** 像值班员一样集中读数据。比如一次请求返回温度和湿度，让两个实体从同一份缓存取值；不让每个属性各请求一次，也不把断网读数伪造为 0°C。

### 动手实践（新手可跳过）

1. 设置配置条目时创建客户端与协调器，等待首次刷新成功，再将协调器放进 `entry.runtime_data` 并转发加载平台。轮询间隔根据设备限制和用途设定，不复制旧例数字；异步代码不直接做阻塞 I/O。
2. 传感器用稳定的 `unique_id`，同设备实体用 `device_info` 关联；数值、单位与可用性分别处理。网络暂断与凭据失效走不同分支。卸载后确认周期刷新与监听不再触发。
3. 用模拟服务和 pytest 覆盖五个现象：正确表单、错误/重复表单、首刷失败重试、刷新后实体更新、卸载无残留。观察失败分支，用小样例验证重连；不让单元测试触碰家庭设备或真实账户。
4. 分发前检查目录结构、manifest、版本与 `hacs.json`，跑 hassfest 和 HACS 校验，再在干净测试实例检查安装、升级和卸载。通过校验不等于自动收录。

[数据获取](https://contributors.home-assistant.io/core/integrations/fetching-data/) · [配置条目生命周期](https://contributors.home-assistant.io/core/integrations/config-entries/) · [HACS 发布要求](https://www.hacs.xyz/docs/publish/integration/)

## 快速自检

模拟设备断网：现有实体应变为不可用或由集成按正确语义处理，不应显示人为捏造的 0°C。恢复连接后应能重新读到温度。

## 深入查原文

先准备测试实例：[[homeassistant/Home Assistant 三种部署方式对比与选型|部署选型与首次安装]]。
