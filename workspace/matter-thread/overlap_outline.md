# 笔记重合检查

Matter Thread 应用层 边界路由器 配网 为什么用

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/workspace/hermes-home-assistant/output/final_note.md:2409 · 7.3 暴露列表：设计意图 ≠ 运行期边界
匹配词：为什、什么、应用、用层、边界

> 结论：**暴露列表是官方设计意图，不是运行期强制边界。** 你应当把它理解为「降低了模型误触的概率」，而不是「就算模型胡来也碰不到锁」。这也是为什么 7.1 / 7.2 的**用户级权限**才是本章真正的防线——暴露列表在应用层，用户权限在 API 层。

## /Users/zhqznc/Documents/项目/workspace/tailscale-subnet-router-fnos/output/final_note.md:57 · 第一章 为什么需要子网路由器——原理与架构速览
匹配词：为什、什么、由器、路由

> > 通用概念可先看 [[内网穿透/Tailscale使用教程.md]]。本章建立全局认知，后续所有配置都在兑现本章的某一环条件。

## /Users/zhqznc/Documents/项目/workspace/domain-name-concepts/output/final_note.md:174 · 第二次为什么快：缓存
匹配词：为什、什么、由器、路由

> > [!note] 实操提示
> > 部分路由器也会做 DNS 缓存，视型号而定。如果你改了某些网络设置却感觉「半天不生效」，路由器里那份旧缓存有时也是原因之一——背后的道理同样是缓存还没过期，到第六节一起说清。

## /Users/zhqznc/Documents/项目/workspace/haos-tailscale-subnet-router/output/final_note.md:84 · 1.2.1 为什么保持 SNAT 开着是「零额外配置」的那条路
匹配词：为什、什么、由器、路由

> SNAT 把源地址改写成子路由器自己的 LAN 地址，打印机看到的请求就成了「局域网里一台认识的机器」，回包顺原路回到 HAOS 再进隧道。官方描述：「allows subnet devices to see the traffic originating from the subnet router, and this simplifies routing configuration.」（见 [插件 DOCS.md](https://raw.githubusercontent.com/hassio-addons/

## /Users/zhqznc/Documents/项目/workspace/tailscale-subnet-router-fnos/output/final_note.md:164 · 2.2 推荐版 Compose（privileged，省心）
匹配词：为什、么用、什么、路由

> > [!note] 为什么用 host 网络
> > Docker 对 host 网络不额外创建 iptables 规则（来源 S8），且 tailscaled 需在宿主机网络命名空间建 `tailscale0`、改路由。这是社区共识基线（来源 S2, S3, S0）。

## /Users/zhqznc/Documents/项目/workspace/haos-tailscale-subnet-router/output/final_note.md:86 · 1.2.1 为什么保持 SNAT 开着是「零额外配置」的那条路
匹配词：为什、什么、由器、路由

> > [!warning] 别把它讲成「关了就必定不通」
> > 官方明确说，关 SNAT 后**必须**补一条回程路由，把 `100.64.0.0/10` 指向子路由器的 LAN IP，且只能落在设备自身、VPC 或 DHCP 上（见 [官方 Subnet routers 文档](https://tailscale.com/docs/features/subnet-routers)）。维护者在 #415 的实测更直接：「it just works, with userspace enabled/disabled, sn

## /Users/zhqznc/Documents/项目/workspace/matt-pocock-skills-usage-guide/output/final_note.md:432 · 3.3.2 /ask-matt 中央路由器
匹配词：什么、由器、路由

> `/ask-matt` 是**中央路由器**：你不需要记住 22 个 skill 各自该什么时候用，只记这一个命令。

## /Users/zhqznc/Documents/项目/workspace/matt-pocock-skills-usage-guide/output/final_note.md:440 · 3.3.2 /ask-matt 中央路由器
匹配词：什么、由器、路由

> **什么时候用它**：刚上手、或不确定下一步该敲哪个命令时。它是零成本入口——敲错也不会执行任何东西，只是拿建议。


## 复用决策

- 匹配性质：全部为词语误命中（「应用层」「路由器」「为什么」「什么」等通用词），无同主题现有成稿。
- 选择：**CREATE**（按 P0 既定选择新建独立入门概念篇），不合并、不更新旧文。
- 理由：库内无 Matter/Thread 协议讲解内容；`ai-smart-home-system` 仅标签级提及。
