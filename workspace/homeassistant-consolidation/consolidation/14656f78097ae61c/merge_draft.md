---
title: "数据刷新、实体、测试和分发"
tags: [HomeAssistant]
created: 2026-12-25
updated: 2026-12-25
status: draft
source_project: homeassistant
---

# 数据刷新、实体、测试和分发

多个实体读同一台设备时，用 **DataUpdateCoordinator** 像值班员一样集中取数，而不是每个实体各请求一次。一次读回温湿度，实体属性只是从缓存取值；网络错误不伪造为 0。

### 动手实践（新手可跳过）

1. `async_setup_entry` 建好客户端和协调器，先 `await coordinator.async_config_entry_first_refresh()`，把协调器放入 `entry.runtime_data`，再等待 `async_forward_entry_setups` 加载平台。循环中不直接调用阻塞 I/O。
2. 传感器读取共享数据，使用稳定的 `unique_id` 与 `device_info` 关联设备；失败时区分网络暂时不可达与授权失效。卸载时检查平台、监听和连接是否被清理。
3. 用 pytest 在测试环境验证「表单成功和失败」「重复设备」「首刷失败重试」「刷新后实体状态」「卸载后无残留」。禁止对真实家居或真实账户运行单元测试。日志及错误样本去除令牌、地址和设备标识。
4. 最后做社区分发：仓库内用正确的目录结构与 `hacs.json`，检查 manifest 和版本，做 hassfest 与 HACS 校验，打一个明确版本，并在干净实例实测安装、升级和卸载。通过校验不代表自动获得收录。

[数据获取](https://contributors.home-assistant.io/core/integrations/fetching-data/) · [配置条目生命周期](https://contributors.home-assistant.io/core/integrations/config-entries/) · [HACS 发布要求](https://www.hacs.xyz/docs/publish/integration/)
