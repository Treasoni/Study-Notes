---
title: "共享刷新、测试与分发"
tags:
  - 智能家居/HomeAssistant
created: 2026-12-25
updated: 2026-12-25
type: study-note
---

# 共享刷新、测试与分发

用 **DataUpdateCoordinator** 像值班员一样集中读数据。比如一次请求返回温度和湿度，让两个实体从同一份缓存取值；不让每个属性各请求一次，也不把断网读数伪造为 0°C。

### 动手实践（新手可跳过）

1. 设置配置条目时创建客户端与协调器，等待首次刷新成功，再将协调器放进 `entry.runtime_data` 并转发加载平台。轮询间隔根据设备限制和用途设定，不复制旧例数字；异步代码不直接做阻塞 I/O。
2. 传感器用稳定的 `unique_id`，同设备实体用 `device_info` 关联；数值、单位与可用性分别处理。网络暂断与凭据失效走不同分支。卸载后确认周期刷新与监听不再触发。
3. 用模拟服务和 pytest 覆盖五个现象：正确表单、错误/重复表单、首刷失败重试、刷新后实体更新、卸载无残留。观察失败分支，用小样例验证重连；不让单元测试触碰家庭设备或真实账户。
4. 分发前检查目录结构、manifest、版本与 `hacs.json`，跑 hassfest 和 HACS 校验，再在干净测试实例检查安装、升级和卸载。通过校验不等于自动收录。

[数据获取](https://contributors.home-assistant.io/core/integrations/fetching-data/) · [配置条目生命周期](https://contributors.home-assistant.io/core/integrations/config-entries/) · [HACS 发布要求](https://www.hacs.xyz/docs/publish/integration/)
