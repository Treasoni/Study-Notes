# 第一章：先建立心智模型，Matter 管说什么 Thread 管怎么送

Matter 管“说什么”：它是让不同品牌设备听懂同一套指令的通用规则（标准）。Thread 管“怎么送”：它是承载这类设备的低功耗无线网络。两者不是二选一，而是上下配合，同一套 Matter 也能跑在 Wi-Fi 或以太网上[^c1-S7][^c1-S8]。

可以把智能家居想成一场跨国会议：Matter 是大家约定一起说的普通话，规定灯怎么开、温度怎么报；Thread 是会议室之间修的低功耗小路，负责把话送到门口。所以看到“Matter over Thread”，意思是这台设备用 Matter 规定“说什么”、用 Thread 负责“怎么送”；换成 Matter over Wi-Fi，只是把底层网络换成 Wi-Fi[^c1-S8]。

下面这些词会反复出现，读到哪查哪，不用背：

| 名词 | 一句大白话 |
|---|---|
| Matter | 不同品牌智能设备共同遵守的“普通话”，一套应用层互通标准；应用层＝最贴近功能用法的那层[^c1-S7] |
| Thread | 给低功耗设备用的无线“道路”，基于 IEEE 802.15.4 的 IPv6 Mesh 网络[^c1-S3][^c1-S6] |
| CSA（连接标准联盟） | 制定并推动 Matter 的行业联盟，Matter 工作组设在其中[^c1-S7] |
| Thread Group | 制定并推广 Thread 标准的行业组织[^c1-S3] |
| IPv6 | 互联网协议的新版本，给每个设备分配可路由的地址[^c1-S6] |
| IEEE 802.15.4 | 一种省电、短距离的无线通信技术，Thread 的底层[^c1-S3][^c1-S6] |
| 6LoWPAN | 把 IPv6 数据压缩后装进 802.15.4 小包的适配层[^c1-S6] |
| Mesh（网状网络） | 设备彼此接力转发，把信号传得更远[^c1-S6] |
| Thread 边界路由器 | 一边连 Thread 网络、一边连家中 Wi-Fi 或以太网，负责转发数据的设备[^c1-S6] |
| Matter 控制器 | 下发指令、管理设备的平台或软件，如 Apple Home、Google Home、Home Assistant[^c1-S1][^c1-S4] |
| Fabric | Matter 对“一张 Matter 网络”的叫法，每个控制器各有一张[^c1-S4] |
| Commissioning（配网） | 把新设备加入某个 Matter 控制器的过程，类似 Zigbee / Z-Wave 的配对[^c1-S4] |
| Multi-Admin（多管理员） | 把同一台设备分享给多个平台或控制器一起管理[^c1-S1][^c1-S4] |

再把两者的分工并排看一眼：

| 对比项 | Matter | Thread |
|---|---|---|
| 定位 | 应用层互通标准（说什么） | 低功耗无线网络（怎么送） |
| 所在层 | 应用层，可跑在 Thread、Wi-Fi、以太网上[^c1-S7][^c1-S8] | 网络层（负责把数据送到目的地），底层是 IEEE 802.15.4[^c1-S3][^c1-S6] |
| 谁制定 | CSA 内的 Matter 工作组[^c1-S7] | Thread Group[^c1-S3] |
| 一句话职责 | 统一不同品牌设备的语言，让它们互相听懂[^c1-S7] | 提供可自愈的 IPv6 Mesh 网络，并经边界路由器连到家中网络[^c1-S6] |

## 本篇读法

本章先立分工；第二、三章分别讲 Matter 的语言规则和 Thread 的组网方式，第四章把两者接起来讲链路与配网，第五章谈为什么用、代价与误解。Zigbee、Z-Wave、Wi-Fi、蓝牙只作对比参照，不展开协议细节；也不写 SDK 代码、品牌机型推荐和抓包调试。

[^c1-S1]: CSA：[Build With Matter — Smart Home Device Solution](https://csa-iot.org/all-solutions/matter/)，检索 2026-12-27。
[^c1-S3]: Thread Group：[What is Thread? — Thread Overview](https://www.threadgroup.org/What-is-Thread/Overview)，检索 2026-12-27。
[^c1-S4]: Home Assistant Docs：[Matter](https://www.home-assistant.io/integrations/matter/)，检索 2026-12-27。
[^c1-S6]: Thread Group：[Thread Network Fundamentals v3（PDF）](https://www.threadgroup.org/Portals/0/documents/support/Thread%20Network%20Fundamentals_v3.pdf)，检索 2026-12-27。
[^c1-S7]: CSA：[project-chip/connectedhomeip README](https://github.com/project-chip/connectedhomeip)，检索 2026-12-27。
[^c1-S8]: Evezone：[Zigbee vs Z-Wave vs Matter vs Wi-Fi Protocols 2026](https://evezone.evetech.co.za/deep-dives/zigbee-vs-z-wave-vs-matter-vs-wi-fi-which-smart-home-protocol-wins-in-2026)，检索 2026-12-27。
