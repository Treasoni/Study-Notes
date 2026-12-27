# 第二章：Matter 是什么，让不同品牌说同一种语言的应用层标准

Matter 是一套统一、开源的应用层连接标准，由 CSA（连接标准联盟）里的 Matter 工作组制定，基于 IP（互联网协议，设备联网通信的统一规则）构建，兼容 Thread 与 Wi-Fi 两种网络传输，目标是简单、可靠、可互操作[^c2-S7]。它规定设备之间怎么交流，却不发明新的无线电，所以是应用层标准，不是无线技术。

可以把它想成一份通用菜谱：只规定菜怎么做，不规定用哪种炉灶；换个炉灶照样能做。Matter 就是那份菜谱，Thread 和 Wi-Fi 是炉灶。所以“Matter over Wi-Fi”只是把底下的炉灶从 Thread 换成 Wi-Fi，做法完全一样[^c2-S8]。

## 为什么是应用层

应用层是最贴近功能用法的一层，例如“把灯打开”“把温度调到 24℃”。官方架构说明很直接：协议定义部署在设备上的应用层，以及用来维持互通的几种链路层[^c2-S7]。它不定义自己的 radio（无线电），而是跑在 Wi-Fi、以太网或 Thread 之上[^c2-S8]。把三层摞起来看：

| 层 | Matter over Thread | Matter over Wi-Fi |
|---|---|---|
| 应用层 | Matter：统一的语言规则 | Matter：同一套规则 |
| 网络层 | Thread：IPv6 + 6LoWPAN | Wi-Fi 网络中的 IPv6 |
| 链路与物理层 | IEEE 802.15.4 | IEEE 802.11 |

链路与物理层负责把信号送出去，IEEE 802.11 就是 Wi-Fi 在这一层的编号。所以 Matter 设备的续航和覆盖，取决于它底下走的是 Wi-Fi 还是 Thread，而不是 Matter 本身[^c2-S8]。

## 它解决什么、包含什么

它针对的痛点是品牌与私有生态碎片化：一台为某平台买的设备，不肯为另一家工作；开发者也得为每个生态重复适配[^c2-S8][^c2-S1]。Matter 把它们统一起来，官方对开发者说“更少的重复集成、一条跨生态的开发路径”，给消费者的是“更广的可互操作设备、跨品牌一致的配网体验”[^c2-S1]。

规范由四份文档组成[^c2-S2]：

- **Core**：基础组件、交互方式和通用流程；
- **Application Cluster**：每个功能簇（如开关、调光）的数据模型，含属性、命令、事件；
- **Device Library**：定义设备类型，并规定每类设备必须实现哪些功能簇；
- **Namespace**：跨多个功能簇共用的数据格式（1.2 起加入）。

## 版本、能力与安全

规范通常一年两次 minor release（小版本，春秋各一次），按 major.minor.patch 编号，小版本带来新设备类型和功能[^c2-S2]。1.0 于 2022-11 发布，初始覆盖照明、插座、门锁、温控器、窗帘、传感器和媒体；最新 1.6.0 于 2026-06 发布，新增 NFC 配网（手机贴近设备即可配网，作为蓝牙配网的替代）等[^c2-S2]。但版本号只是规范进度，不等于功能保证：新功能还要平台和设备厂商都实现，买设备时要看具体功能而非盒上的版本号[^c2-S9]。

能力上，Matter 目前支持 30+ 设备类型，涵盖照明、温控、门锁、摄像头与门铃、安全、能源管理等[^c2-S1]。安全是它的设计底色：认证入网（入网前先验证设备身份）、加密通信和标准化安全机制[^c2-S1]。官方 SDK 列出的设计目标包括可互操作（任何通过 Matter 认证的设备在用户许可下可互相通信）、用户控制（最终用户决定授权）、安全与开放等[^c2-S7]。

它已经部署在 Apple Home、Google Home、Amazon Alexa、Samsung SmartThings 和 Home Assistant 上[^c2-S1]。Matter 只管“说什么”，负责“怎么送”的那一层，下一章讲 Thread。

[^c2-S1]: CSA：[Build With Matter — Smart Home Device Solution](https://csa-iot.org/all-solutions/matter/)，检索 2026-12-27。
[^c2-S2]: Matter Handbook：[Specification](https://handbook.buildwithmatter.com/specification/)，检索 2026-12-27。
[^c2-S7]: CSA：[project-chip/connectedhomeip README](https://github.com/project-chip/connectedhomeip)，检索 2026-12-27。
[^c2-S8]: Evezone：[Zigbee vs Z-Wave vs Matter vs Wi-Fi Protocols 2026](https://evezone.evetech.co.za/deep-dives/zigbee-vs-z-wave-vs-matter-vs-wi-fi-which-smart-home-protocol-wins-in-2026)，检索 2026-12-27。
[^c2-S9]: mefmobile：[Matter 1.4 Support: Apple, Google, Alexa, SmartThings and Home Assistant](https://mefmobile.org/matter-1.4-has-the-right-ideas-for-the-future-home-but-support-is-still-fragmented/)，检索 2026-12-27。
