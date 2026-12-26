# 笔记重合检查

CDN 站点 边缘节点 缓存 回源 加速域名 源站 有什么用

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:556 · 5.5 加速取舍（只做定性）
匹配词：cdn、加速、回源、源站、缓存、缘节、节点、边缘

> -|---|---|
> | 物理距离缩短 | 连到地理更近的数据中心（来源：A-1 \| `## Latency`） | 回源链路更长 | 未命中时走 POP → regional edge cache → 源站，多一跳（来源：A-3 \| `###### How regional caches work`） |
> | 连接复用与 TLS false start | 降低握手开销（来源：A-1 \| `## Latency`） | 请求不经缓存 | 代理类方法（PUT/POST/PATCH/OPTIONS/DELETE

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:188 · 1.4 三张对比表
匹配词：cdn、加速、源站、缓存、缘节、节点、边缘

> > [!tip] 大白话
> > 把 CDN 想成小区门口的便利店：货其实都从远处的大仓库（源站）来，但常买的东西已经预先放在你楼下（边缘节点缓存）——你下楼两步就拿到，不用每次都跑一趟仓库。所以「CDN 加速」本质上是**把货提前搬到离你近的地方**；而一旦要买的是店里没有的东西（缓存未命中、动态内容），还是得回仓库取，只是取货的路线被就近的店长优化过。而「CDN 挡在源站前面」这件事则相当于：所有快递都先送到便利店，再由便利店转交给你——**别人看到的是便利店的地址，看不到仓库在哪**。

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:5 · 目录
匹配词：cdn、什么、加速、域名、源站、缓存、节点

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

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:175 · 1.4 三张对比表
匹配词：回源、源站、缓存、缘节、节点、边缘

> | 情形 | 谁响应 | 源站是否被联系 |
> |---|---|---|
> | 缓存命中 | 边缘节点用缓存副本直接返回 | 否 |
> | 未命中 / 内容不可缓存（动态内容） | 回源取回后由边缘节点返回 | **是**，且每次源站响应都消耗一次带宽 |

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:99 · 第 1 章 CDN 是什么
匹配词：cdn、什么、加速、域名、源站、缓存

> 「套 CDN」这个动作在教程里常常只有一句话：把域名挂到 Cloudflare，打开小黄云。但如果不先弄清 CDN 到底是什么，这一步就会变成凭感觉动手——你既不知道它替你挡住了什么，也不知道它会在哪里反过来咬你一口。这一章只解决一个问题：CDN 是「帮你加速的缓存网络」，还是「挡在源站前面的反向代理」？

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:206 · 本章小结
匹配词：cdn、加速、回源、源站、缓存、节点

> - CDN 是地理分布的服务器群，通过把内容缓存在离用户更近处来加速分发；它**不托管内容、不能替代虚拟主机**（来源：A-1 | 首段、`## Is a CDN the same as a web host?`）。
> - 一次请求的链路是：用户 → 就近 POP → 缓存命中直接返回；未命中则回源，**首字节到达即开始向用户转发并写入缓存**（来源：A-3 | 步骤 2–3.3）。
> - 请求到节点有 DNS unicast 与 anycast 两条路；anycast 用「同一 IP、多节点宣告」实现就近与故障切换，

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:115 · 1.2 一次请求的完整链路
匹配词：源站、缓存、缘节、节点、边缘

> 1. 用户请求某个对象（例如一张图片或一个 HTML 文件）；
> 2. **DNS 把请求路由到最能服务该请求的 POP（边缘节点）**，通常就是时延最近的那个；
> 3. 边缘节点检查自己的缓存——命中就直接返回给用户；
> 4. 未命中时，边缘节点比对 distribution 里的规格，把请求转发给你的源站；
> 5. 源站把对象送回边缘节点；
> 6. **从源站到达的第一个字节开始**，边缘节点就把对象转发给用户，同时把它写入缓存，供下次请求使用。

## /Users/zhqznc/Documents/项目/workspace/vps-node-cdn-rescue/output/final_note.md:220 · 第 2 章 为什么 CDN 能救被墙节点（原理与边界）
匹配词：cdn、什么、加速、缓存、节点

> 上一章我们把 CDN 讲成了「缓存 + 加速」，但缓存与加速本身与被墙无关——纯缓存的 CDN 不会让节点更难封。真正让它能救节点的，是它在网络拓扑里的第二个身份，以及这个身份背后的三层原理。本章要回答：套上 CDN 后，封锁方「看得见」的是什么？这层保护从哪来，又到哪为止？

