# 笔记重合检查

CDN 站点 内容分发网络 缓存 边缘节点 加速 源站 是什么 有什么用

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:103 · 1.1 它是什么
匹配词：cdn、什么、内容、分发、加速、发网、容分、是什、缓存、网络

> CDN（Content Delivery Network，内容分发网络）是**地理分布的一组服务器**，通过把内容缓存在离用户更近的位置来加速分发；缓存对象是加载网页所需的各类资源——HTML 页面、JavaScript 文件、样式表、图片与视频（来源：A-1 | 首段 / `## What is a CDN?`）。官方称如今多数网页流量都经由 CDN 提供，包括 Facebook、Netflix、Amazon 这类大站（来源：A-1 | `## What is a CDN?`）。

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:105 · 1.1 它是什么
匹配词：cdn、什么、内容、是什、源站、缓存、网络、边缘

> 这里有一个最常见的误解要先拆掉：**CDN 不托管内容，也不能替代虚拟主机**。官方原话是，CDN 不 host content、不能取代正经的 web hosting，它做的是在网络边缘（network edge）缓存内容从而提升性能（来源：A-1 | `## Is a CDN the same as a web host?`）。你的源站仍是内容的唯一出处，CDN 只是在它前面多放了一层货架。

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:188 · 1.4 三张对比表
匹配词：cdn、内容、加速、源站、缓存、缘节、节点、边缘

> > [!tip] 大白话
> > 把 CDN 想成小区门口的便利店：货其实都从远处的大仓库（源站）来，但常买的东西已经预先放在你楼下（边缘节点缓存）——你下楼两步就拿到，不用每次都跑一趟仓库。所以「CDN 加速」本质上是**把货提前搬到离你近的地方**；而一旦要买的是店里没有的东西（缓存未命中、动态内容），还是得回仓库取，只是取货的路线被就近的店长优化过。而「CDN 挡在源站前面」这件事则相当于：所有快递都先送到便利店，再由便利店转交给你——**别人看到的是便利店的地址，看不到仓库在哪**。

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:5 · 目录
匹配词：cdn、什么、内容、加速、是什、源站、缓存、节点

> - [[#导读：节点被墙之后，还有第二条路]]
>   - [[#0.1 三个场景先分清]]
>   - [[#0.2 本篇不做什么]]
>   - [[#0.3 阅读路线]]
> - [[#第 1 章 CDN 是什么]]
>   - [[#1.1 它是什么]]
>   - [[#1.2 一次请求的完整链路]]
>   - [[#1.3 带具体值的例子：一条记录，两种答案]]
>   - [[#1.4 三张对比表]]
>   - [[#1.5 顺带说清代价]]
> - [[#第 2 章 为什么 CDN 能救被墙节点（原理与边界）]]
>   - [[#2.1

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:220 · 第 2 章 为什么 CDN 能救被墙节点（原理与边界）
匹配词：cdn、什么、加速、是什、缓存、网络、节点

> 上一章我们把 CDN 讲成了「缓存 + 加速」，但缓存与加速本身与被墙无关——纯缓存的 CDN 不会让节点更难封。真正让它能救节点的，是它在网络拓扑里的第二个身份，以及这个身份背后的三层原理。本章要回答：套上 CDN 后，封锁方「看得见」的是什么？这层保护从哪来，又到哪为止？

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:99 · 第 1 章 CDN 是什么
匹配词：cdn、什么、加速、是什、源站、缓存、网络

> 「套 CDN」这个动作在教程里常常只有一句话：把域名挂到 Cloudflare，打开小黄云。但如果不先弄清 CDN 到底是什么，这一步就会变成凭感觉动手——你既不知道它替你挡住了什么，也不知道它会在哪里反过来咬你一口。这一章只解决一个问题：CDN 是「帮你加速的缓存网络」，还是「挡在源站前面的反向代理」？

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:206 · 本章小结
匹配词：cdn、内容、分发、加速、源站、缓存、节点

> - CDN 是地理分布的服务器群，通过把内容缓存在离用户更近处来加速分发；它**不托管内容、不能替代虚拟主机**（来源：A-1 | 首段、`## Is a CDN the same as a web host?`）。
> - 一次请求的链路是：用户 → 就近 POP → 缓存命中直接返回；未命中则回源，**首字节到达即开始向用户转发并写入缓存**（来源：A-3 | 步骤 2–3.3）。
> - 请求到节点有 DNS unicast 与 anycast 两条路；anycast 用「同一 IP、多节点宣告」实现就近与故障切换，

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:556 · 5.5 加速取舍（只做定性）
匹配词：cdn、加速、源站、缓存、缘节、节点、边缘

>  `## Latency`） | 回源链路更长 | 未命中时走 POP → regional edge cache → 源站，多一跳（来源：A-3 \| `###### How regional caches work`） |
> | 连接复用与 TLS false start | 降低握手开销（来源：A-1 \| `## Latency`） | 请求不经缓存 | 代理类方法（PUT/POST/PATCH/OPTIONS/DELETE）与动态请求**直接回源**（来源：A-3 \| `###### Note`） |
> |

