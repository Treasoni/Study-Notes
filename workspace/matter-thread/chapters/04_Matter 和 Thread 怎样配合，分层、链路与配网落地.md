# 第四章：Matter 和 Thread 怎样配合，分层、链路与配网落地

「Matter over Thread」不是二选一，而是同一套 Matter 语言跑在 Thread 这条底层网络上；底层换成 Wi-Fi 或以太网，Matter 的规则不变[^c4-S7]。本章把两层接起来：一次开灯请求怎样走、边界路由器和控制器各管什么，以及一台设备怎样从开箱到可用。

可以把这条链路想成小区快递：智能灯是寄件人，Thread 邻居是接力的小区接驳车，边界路由器是小区大门，Matter 控制器是下单的收件方。所以边界路由器只把包裹递出小区、不拆封——Matter 通信是加密的，它只转发数据、读不到内容[^c4-S4]；真正按 Matter 规则看懂“开灯”的，是控制器。类比到这里为止：快递员还看得见面单，边界路由器连“面单”也看不到。

## 一次开灯请求的链路

你在平台 App 里点“开灯”，指令从控制器出发，沿下面这条链送到灯；灯执行后的确认和状态再沿原路返回[^c4-S4]。

```text
智能灯（Thread 设备）
   ↕  Matter 指令与状态（全程加密）
Thread 邻居（路由器）── 接力转发（Mesh）
   ↕
Thread 边界路由器 ── 只转发，不读内容
   ↕  家里 Wi-Fi / 以太网
Matter 控制器 / 平台 App
```

各角色的职责是：

| 角色 | 常见形态举例 | 职责 |
|---|---|---|
| Thread 设备 | 智能灯、门磁、传感器 | 说 Matter 语言，加入某张 Thread 网络 |
| Thread 路由器 | 常供电的 Thread 设备 | 替邻居接力转发数据包[^c4-S4] |
| Thread 边界路由器 | HomePod mini、Apple TV 4K、Nest Hub、Home Assistant 加 OpenThread Border Router | 一边连 Thread、一边连 Wi-Fi 或以太网，转发加密数据[^c4-S4][^c4-S5] |
| Matter 控制器 | Apple Home、Google Home、Home Assistant 等平台 | 持有 fabric，下发指令、管理设备 |
| 平台 App | 手机上的控制界面 | 人的入口，把点击变成 Matter 指令 |

有些硬件同时承担两个角色，例如 HomePod mini 既是 Thread 边界路由器，也可作 Apple Home 的控制中枢；但角色要分开记：边界路由器管“送”，控制器管“懂和管”。没有边界路由器，Thread 设备就出不了家门[^c4-S4]。

## Fabric 与 Multi-Admin：一张网与多张网

Fabric（Matter 对“一张 Matter 网络”的叫法）跟着控制器走：每个控制器各有一张 fabric[^c4-S4]。同一台设备可以同时加入多张：直接配进 Home Assistant 是一张，再从 Apple Home 分享过来又加一张。在控制器里能查看设备加入了哪些 fabric，也能逐个移除[^c4-S4]。

Multi-Admin（多管理员）就是把设备分享给多个平台：不用再按设备上的按钮，在已加入的控制器里生成分享码，另一个平台的 App 扫码或输入分享码即可加入[^c4-S4]。Matter 已部署在 Apple Home、Google Home、Alexa、SmartThings、Home Assistant 上，并支持跨生态的增强多管理员分享[^c4-S1]。

## 从开箱到可用：配网 Commissioning

Commissioning（配网）是把设备加入某个 Matter 控制器的过程，相当于 Zigbee / Z-Wave 的配对[^c4-S4]。概念上分四步：

1. **买前看标志**：包装上同时找 Matter 标志和 Thread 或 Wi-Fi 标志；确认设备或说明书上有二维码或配网数字码——重置设备后还要靠它重新配网，建议拍照留存[^c4-S4]。
2. **准备控制器和边界路由器**：控制器就是你选的平台（Apple Home、Google Home、Home Assistant 等）；Thread 设备还要求附近有边界路由器，如 HomePod mini、Apple TV 4K、Nest Hub，或 Home Assistant 加 OpenThread Border Router[^c4-S4][^c4-S5]。Wi-Fi 设备不需要边界路由器。
3. **手机蓝牙扫码配网**：打开平台 App 扫设备二维码或输入数字码，选“新设备”，完成加入[^c4-S4]。Thread 设备还要求手机持有这张 Thread 网络的凭据，类似 Wi-Fi 密码[^c4-S4][^c4-S5]。Matter 1.6 起，NFC 配网可作为蓝牙的替代：手机贴近设备即可完成[^c4-S2]。
4. **分享给其他平台**：在控制器里生成分享码，另一个平台扫码加入，就是上面的 Multi-Admin[^c4-S4]。

这些硬件形态只说明“谁在扮演哪个角色”，不是选购推荐；具体操作步骤见各平台文档。

Matter 管说同一种语言，Thread 管把话送到，边界路由器负责出小区，控制器负责懂和管。下一章看这套组合为什么值得用、又要付出什么代价。

[^c4-S1]: CSA：[Build With Matter — Smart Home Device Solution](https://csa-iot.org/all-solutions/matter/)，检索 2026-12-27。
[^c4-S2]: Matter Handbook：[Specification](https://handbook.buildwithmatter.com/specification/)，检索 2026-12-27。
[^c4-S4]: Home Assistant Docs：[Matter](https://www.home-assistant.io/integrations/matter/)，检索 2026-12-27。
[^c4-S5]: Home Assistant Docs：[Thread](https://www.home-assistant.io/integrations/thread/)，检索 2026-12-27。
[^c4-S7]: CSA：[project-chip/connectedhomeip README](https://github.com/project-chip/connectedhomeip)，检索 2026-12-27。
