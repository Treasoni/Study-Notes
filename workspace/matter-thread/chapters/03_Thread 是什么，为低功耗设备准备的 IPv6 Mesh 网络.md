# 第三章：Thread 是什么，为低功耗设备准备的 IPv6 Mesh 网络

Thread 是为智能家居与楼宇设计的低功耗 IPv6 无线 Mesh 网络协议：IPv6 是互联网协议的新版本，每个设备都有可路由地址；Mesh 指设备彼此接力转发；底层用省电、短距离的 IEEE 802.15.4 无线技术，由 Thread Group 制定[^c3-S3][^c3-S6]。它只负责把数据送到，不管应用层用什么“语言”，这正是 Matter 能跑在它上面的前提[^c3-S3]。它面向电池供电的小设备：单张网络最多 32 个活跃路由器、511 台设备，能自动绕开故障节点[^c3-S6]。

可以把 Thread 想成小区里的电动接驳车队：车小省电，车辆互相接力把货送到最里面的楼，每辆车都看得懂门牌号。所以它适合门磁、按钮、传感器这类偶尔发一条小消息的设备，而不是摄像头那种一直传大流量的设备。拆开看，它的协议栈自上而下是：

| 层 | 作用 | 一句大白话 |
|---|---|---|
| UDP / DTLS | 传输与安全 | UDP 是轻量的“寄件方式”，DTLS 给它加上加密和身份验证 |
| IPv6 | 地址与路由 | 每个设备都有可路由地址，能直接接入 IP 网络[^c3-S5] |
| 6LoWPAN | IPv6 压缩适配 | 把 IPv6 包头压小，才装得进 802.15.4 的小包[^c3-S6] |
| IEEE 802.15.4 | 无线链路与物理层 | 省电、短距离的无线技术，Thread 的地基[^c3-S6] |

网络里的设备按职责分五种角色[^c3-S6]：

| 角色 | 职责 |
|---|---|
| 边界路由器（Border Router） | 一边连 Thread、一边连 Wi-Fi 或以太网，在两边转发数据[^c3-S6] |
| Leader | 从路由器中动态选出一个，分配路由器地址、做网络决策；它失效会有别的路由器接替[^c3-S6] |
| Router | 常供电设备，转发数据包、帮新设备入网，不睡觉[^c3-S6] |
| End Device | 终端设备，只通过自己的父路由器收发，不替别人转发[^c3-S6] |
| Sleepy End Device（低功耗休眠设备） | 平时关掉无线电休眠，定时醒来；父路由器会替它缓存消息[^c3-S5][^c3-S6] |

组网特性上，Mesh 能绕过故障路由器自愈，Leader 失效也会自动重选；不过家里只有一个边界路由器时，它断电就没有替代出口[^c3-S6]。安全上，设备要授权才能入网，网络层通信使用 DTLS 与 AES-128（一种对称加密算法）加密[^c3-S6]。

一次门磁报警大致这样走：电池供电的门磁（通常是 Sleepy End Device）醒过来，把消息交给父路由器，经过一个或多个 Router 接力送到边界路由器，再进入家里的 Wi-Fi 或以太网。

Thread 只定义网络层，不限定应用层。Thread Group 的入门步骤里专门有一步“选择应用层”，可以选其他物联网组织的协议，也可以自己定[^c3-S3]；所以 Matter 能作为应用层跑在 Thread 上，这是两者组合的前提。和两个常见参照比：Wi-Fi 带宽高、适合摄像头，但耗电，设备多了还会给路由器添负担[^c3-S8]；Zigbee 是自带无线电、Mesh 和设备语言的完整协议栈，需要协调器，不像 Thread 那样直接承载 IPv6[^c3-S8]。

Thread 只负责把数据送到，设备之间具体说什么、怎么统一控制，下一章把 Matter 和 Thread 接起来讲。

[^c3-S3]: Thread Group：[What is Thread? — Thread Overview](https://www.threadgroup.org/What-is-Thread/Overview)，检索 2026-12-27。
[^c3-S5]: Home Assistant Docs：[Thread](https://www.home-assistant.io/integrations/thread/)，检索 2026-12-27。
[^c3-S6]: Thread Group：[Thread Network Fundamentals v3（PDF）](https://www.threadgroup.org/Portals/0/documents/support/Thread%20Network%20Fundamentals_v3.pdf)，检索 2026-12-27。
[^c3-S8]: Evezone：[Zigbee vs Z-Wave vs Matter vs Wi-Fi Protocols 2026](https://evezone.evetech.co.za/deep-dives/zigbee-vs-z-wave-vs-matter-vs-wi-fi-which-smart-home-protocol-wins-in-2026)，检索 2026-12-27。
