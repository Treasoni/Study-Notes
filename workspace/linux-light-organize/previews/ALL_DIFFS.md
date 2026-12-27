# 全部草稿差异（original → updated）

仅用于集中审阅，不代表已发布。

## linux/GitHub 国内网络连接超时解决方案/01_现象与诊断.md

```diff
--- original/linux/GitHub 国内网络连接超时解决方案/01_现象与诊断.md
+++ updated/linux/GitHub 国内网络连接超时解决方案/01_现象与诊断.md
@@ -12,7 +12,7 @@
 source_project: github-network-timeout-solution
 ---
 
-> [[README|🏠 首页]] · [[02_根因_GFW如何干扰大陆访问GitHub|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/02_根因_GFW如何干扰大陆访问GitHub|下一章 →]]
 
 # 第 1 章：现象与诊断 — 先确定超时发生在哪一环
 
@@ -113,4 +113,4 @@
 [^c1-4]: ipdodo《GitHub 无法访问？2026 开发者终极网络抢救指南》— https://www.ipdodo.com/news/16580/
 [^c1-5]: StackOverflow Q15240815 — remote end hung up — https://stackoverflow.com/questions/15240815/
 
-> [[README|🏠 首页]] · [[02_根因_GFW如何干扰大陆访问GitHub|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/02_根因_GFW如何干扰大陆访问GitHub|下一章 →]]
```

## linux/GitHub 国内网络连接超时解决方案/02_根因_GFW如何干扰大陆访问GitHub.md

```diff
--- original/linux/GitHub 国内网络连接超时解决方案/02_根因_GFW如何干扰大陆访问GitHub.md
+++ updated/linux/GitHub 国内网络连接超时解决方案/02_根因_GFW如何干扰大陆访问GitHub.md
@@ -12,7 +12,7 @@
 source_project: github-network-timeout-solution
 ---
 
-> [[01_现象与诊断|← 上一章]] · [[README|🏠 首页]] · [[03_方案一_走代理|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/01_现象与诊断|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/03_方案一_走代理|下一章 →]]
 
 # 第 2 章：根因 — GFW 如何干扰大陆访问 GitHub
 
@@ -88,4 +88,4 @@
 [^c2-s4]: TUM 学术综述《Survey on the Chinese Government's Censorship Mechanisms》(2023-06)，https://netintum.de/fileadmin/TUM/NET/NET-2023-06-1.pdf
 [^c2-s5]: ipdodo《GitHub 无法访问？2026 开发者终极网络抢救指南》(2026-03)，https://www.ipdodo.com/news/16580/
 
-> [[01_现象与诊断|← 上一章]] · [[README|🏠 首页]] · [[03_方案一_走代理|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/01_现象与诊断|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/03_方案一_走代理|下一章 →]]
```

## linux/GitHub 国内网络连接超时解决方案/03_方案一_走代理.md

```diff
--- original/linux/GitHub 国内网络连接超时解决方案/03_方案一_走代理.md
+++ updated/linux/GitHub 国内网络连接超时解决方案/03_方案一_走代理.md
@@ -12,7 +12,7 @@
 source_project: github-network-timeout-solution
 ---
 
-> [[02_根因_GFW如何干扰大陆访问GitHub|← 上一章]] · [[README|🏠 首页]] · [[04_方案二_国内镜像加速|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/02_根因_GFW如何干扰大陆访问GitHub|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/04_方案二_国内镜像加速|下一章 →]]
 
 # 第 3 章：方案一 — 走代理：环境变量与各工具配置
 
@@ -258,7 +258,7 @@
 
 ### ⑤ mihomo/Clash 类客户端 → `config.yaml`
 
-走代理的前提是本地有代理客户端在监听 `7890`。如果你用的是 mihomo（Clash 系）且还没写好它的配置文件，可参考 [[linux/Ubuntu服务器配置代理与Docker出网/03_配置config.yaml]] 那份最小可运行模板，复制后替换 `YOUR_SUBSCRIBE_URL`，再 `systemctl reload mihomo` 生效。
+走代理的前提是本地有代理客户端在监听 `7890`。如果你用的是 mihomo（Clash 系）且还没写好它的配置文件，可参考 [[linux/Ubuntu服务器配置代理与Docker出网/03_配置config.yaml|03_配置config.yaml]] 那份最小可运行模板，复制后替换 `YOUR_SUBSCRIBE_URL`，再 `systemctl reload mihomo` 生效。
 
 > [!tip] 大白话：配置文件 = 工具的「值班表」
 > 每个常驻工具（shell、git、npm、docker daemon）各有一张自己的值班表，写在它自己认的门口。你得把代理这条指令贴到它认的那张表上，再喊它重新读一遍（`source` / `restart` / `reload`）才算数。这就是「明明配了却不生效」九成的原因：要么贴错门，要么没喊它重新读。
@@ -277,4 +277,4 @@
 下一章我们换一条不依赖代理的路：国内镜像加速。即使没有代理，npm / pip / go 也能通过镜像源把下载速度拉回正常水平。
 
 
-> [[02_根因_GFW如何干扰大陆访问GitHub|← 上一章]] · [[README|🏠 首页]] · [[04_方案二_国内镜像加速|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/02_根因_GFW如何干扰大陆访问GitHub|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/04_方案二_国内镜像加速|下一章 →]]
```

## linux/GitHub 国内网络连接超时解决方案/04_方案二_国内镜像加速.md

```diff
--- original/linux/GitHub 国内网络连接超时解决方案/04_方案二_国内镜像加速.md
+++ updated/linux/GitHub 国内网络连接超时解决方案/04_方案二_国内镜像加速.md
@@ -12,7 +12,7 @@
 source_project: github-network-timeout-solution
 ---
 
-> [[03_方案一_走代理|← 上一章]] · [[README|🏠 首页]] · [[05_方案三_hosts与gh-proxy工具|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/03_方案一_走代理|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/05_方案三_hosts与gh-proxy工具|下一章 →]]
 
 # 第 4 章：方案二 — 国内镜像加速
 
@@ -118,4 +118,4 @@
 下一章介绍另一类"不改源、不靠代理"的临时手段：hosts 固定 IP 与 gh-proxy 反代前缀，并说明其时效与安全风险。
 
 
-> [[03_方案一_走代理|← 上一章]] · [[README|🏠 首页]] · [[05_方案三_hosts与gh-proxy工具|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/03_方案一_走代理|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/05_方案三_hosts与gh-proxy工具|下一章 →]]
```

## linux/GitHub 国内网络连接超时解决方案/05_方案三_hosts与gh-proxy工具.md

```diff
--- original/linux/GitHub 国内网络连接超时解决方案/05_方案三_hosts与gh-proxy工具.md
+++ updated/linux/GitHub 国内网络连接超时解决方案/05_方案三_hosts与gh-proxy工具.md
@@ -12,7 +12,7 @@
 source_project: github-network-timeout-solution
 ---
 
-> [[04_方案二_国内镜像加速|← 上一章]] · [[README|🏠 首页]] · [[06_Agent场景落地|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/04_方案二_国内镜像加速|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/06_Agent场景落地|下一章 →]]
 
 # 第 5 章：方案三 — hosts 与 gh-proxy 工具
 
@@ -151,4 +151,4 @@
 - **2026-08-29**：补充「容器内不生效」——GitHub520 改的是宿主 `/etc/hosts`，Docker 容器有独立 `/etc/hosts` 与内嵌 DNS，宿主映射不进入容器；给出 `--add-host` / `extra_hosts` 注入与 dnsmasq 动态方案。
 
 
-> [[04_方案二_国内镜像加速|← 上一章]] · [[README|🏠 首页]] · [[06_Agent场景落地|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/04_方案二_国内镜像加速|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/06_Agent场景落地|下一章 →]]
```

## linux/GitHub 国内网络连接超时解决方案/06_Agent场景落地.md

```diff
--- original/linux/GitHub 国内网络连接超时解决方案/06_Agent场景落地.md
+++ updated/linux/GitHub 国内网络连接超时解决方案/06_Agent场景落地.md
@@ -12,7 +12,7 @@
 source_project: github-network-timeout-solution
 ---
 
-> [[05_方案三_hosts与gh-proxy工具|← 上一章]] · [[README|🏠 首页]] · [[07_决策速查表与常见坑|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/05_方案三_hosts与gh-proxy工具|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/07_决策速查表与常见坑|下一章 →]]
 
 # 第 6 章：Agent 场景落地 — 给拉包工具配好网络
 
@@ -120,4 +120,4 @@
 下一章我们把所有方案收拢成一张「决策速查表」：遇到超时先查哪步、有代理和无代理各走哪条路，以及全流程的坑位清单。
 
 
-> [[05_方案三_hosts与gh-proxy工具|← 上一章]] · [[README|🏠 首页]] · [[07_决策速查表与常见坑|下一章 →]]
+> [[linux/GitHub 国内网络连接超时解决方案/05_方案三_hosts与gh-proxy工具|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]] · [[linux/GitHub 国内网络连接超时解决方案/07_决策速查表与常见坑|下一章 →]]
```

## linux/GitHub 国内网络连接超时解决方案/07_决策速查表与常见坑.md

```diff
--- original/linux/GitHub 国内网络连接超时解决方案/07_决策速查表与常见坑.md
+++ updated/linux/GitHub 国内网络连接超时解决方案/07_决策速查表与常见坑.md
@@ -12,7 +12,7 @@
 source_project: github-network-timeout-solution
 ---
 
-> [[06_Agent场景落地|← 上一章]] · [[README|🏠 首页]]
+> [[linux/GitHub 国内网络连接超时解决方案/06_Agent场景落地|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]]
 
 # 第 7 章：决策速查表与常见坑
 
@@ -79,4 +79,4 @@
 - 若干未决问题（代理可用性、Docker 加速器现状、pnpm 共享键、`git://` 意义）留待实操中确认。
 
 
-> [[06_Agent场景落地|← 上一章]] · [[README|🏠 首页]]
+> [[linux/GitHub 国内网络连接超时解决方案/06_Agent场景落地|← 上一章]] · [[linux/GitHub 国内网络连接超时解决方案/README|🏠 首页]]
```

## linux/GitHub 国内网络连接超时解决方案/README.md

```diff
--- original/linux/GitHub 国内网络连接超时解决方案/README.md
+++ updated/linux/GitHub 国内网络连接超时解决方案/README.md
@@ -19,13 +19,13 @@
 
 ## 目录
 
-- [[01_现象与诊断]] — 先确定超时发生在哪一环
-- [[02_根因_GFW如何干扰大陆访问GitHub]] — 根因：GFW 如何干扰大陆访问 GitHub
-- [[03_方案一_走代理]] — 方案一：走代理（环境变量与各工具配置）
-- [[04_方案二_国内镜像加速]] — 方案二：国内镜像加速
-- [[05_方案三_hosts与gh-proxy工具]] — 方案三：hosts 与 gh-proxy 工具
-- [[06_Agent场景落地]] — Agent 场景落地
-- [[07_决策速查表与常见坑]] — 决策速查表与常见坑
+- [[linux/GitHub 国内网络连接超时解决方案/01_现象与诊断|01_现象与诊断]] — 先确定超时发生在哪一环
+- [[linux/GitHub 国内网络连接超时解决方案/02_根因_GFW如何干扰大陆访问GitHub|02_根因_GFW如何干扰大陆访问GitHub]] — 根因：GFW 如何干扰大陆访问 GitHub
+- [[linux/GitHub 国内网络连接超时解决方案/03_方案一_走代理|03_方案一_走代理]] — 方案一：走代理（环境变量与各工具配置）
+- [[linux/GitHub 国内网络连接超时解决方案/04_方案二_国内镜像加速|04_方案二_国内镜像加速]] — 方案二：国内镜像加速
+- [[linux/GitHub 国内网络连接超时解决方案/05_方案三_hosts与gh-proxy工具|05_方案三_hosts与gh-proxy工具]] — 方案三：hosts 与 gh-proxy 工具
+- [[linux/GitHub 国内网络连接超时解决方案/06_Agent场景落地|06_Agent场景落地]] — Agent 场景落地
+- [[linux/GitHub 国内网络连接超时解决方案/07_决策速查表与常见坑|07_决策速查表与常见坑]] — 决策速查表与常见坑
 
 ## 学习路径
 
@@ -37,9 +37,9 @@
 
 ## 相关笔记
 
-- [[linux MOC]]
-- [[Linux换源]]
-- [[Ubuntu curl SSL连接问题排查]]
+- [[linux/linux MOC|linux MOC]]
+- [[linux/Linux换源|Linux换源]]
+- [[linux/Ubuntu curl SSL连接问题排查|Ubuntu curl SSL连接问题排查]]
 - [[linux/Linux网络信息获取与概念/_index|Linux 网络信息获取与概念]]
 
 ## 笔记信息
```

## linux/Linux换源.md

```diff
--- original/linux/Linux换源.md
+++ updated/linux/Linux换源.md
@@ -1,6 +1,8 @@
 ---
+title: Linux 软件源配置
+created: 2026-02-06
+updated: 2026-07-28
 tags: [linux]
-updated: 2026-07-28
 ---
 
 # Linux 软件源配置
@@ -9,7 +11,7 @@
 > **软件源就像应用商店的镜像站点**。将软件源从默认的国外服务器替换为国内镜像，可以大幅提升软件下载和更新速度
 
 > [!tip] 相关文档
-> Ubuntu Server 安装后可参考 [[Ubuntu Server 安装教程]] 进行基础配置。
+> Ubuntu Server 安装后可参考 [[linux/linux系统安装教程/Ubuntu Server 安装教程|Ubuntu Server 安装教程]] 进行基础配置。
 
 ## 核心概念 💡
 
@@ -350,5 +352,5 @@
 - 2026-07-28：新增 Ubuntu 26.04 LTS (resolute) 镜像源配置；更新版本表与 EOL 状态；CentOS 7 EOL 标注及迁移建议；Arch Linux 移除已合并的 [community] 仓库；apt-key 弃用替换为现代 GPG 方式；FAQ 镜像同步检查补充 Ubuntu/Debian 命令；一键换源脚本 sed 补充 HTTPS 匹配
 
 ## 相关文档
-- [[linux MOC]] - Linux 学习笔记索引
-- [[linux如何修改网络信息]] | [[linux的文件权限]]
+- [[linux/linux MOC|linux MOC]] - Linux 学习笔记索引
+- [[linux/linux如何修改网络信息|linux如何修改网络信息]] | [[linux/linux的文件权限|linux的文件权限]]
```

## linux/Linux网络信息获取与概念/01_网络信息查询概览与工具链.md

```diff
--- original/linux/Linux网络信息获取与概念/01_网络信息查询概览与工具链.md
+++ updated/linux/Linux网络信息获取与概念/01_网络信息查询概览与工具链.md
@@ -7,6 +7,8 @@
 source_project: linux-network-info-concepts
 ---
 # 网络信息查询概览与工具链
+
+> [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息|下一章 →]]
 
 ## 一句话说清 Linux 网络信息
 
@@ -125,7 +127,7 @@
 | 网卡 CRC 错误统计 | `ethtool -S eth0` | L2 | 第九章 |
 | 抓包分析 | `tcpdump -i eth0` | L2-L7 | 第十章 |
 
-> 完整速查表（含 30+ 场景、链式排查流程、输出解读）见 [[11_网络查询命令速查表\|附录：命令速查表]]。
+> 完整速查表（含 30+ 场景、链式排查流程、输出解读）见 [[linux/Linux网络信息获取与概念/11_网络查询命令速查表|附录：命令速查表]]。
 
 > [!tip] 快速记忆口诀
 > **"链路看 `link`，地址看 `addr`，路由看 `route`，邻居看 `neigh`"**——`ip` 工具的四个主命令覆盖了 80% 的日常查询需求。
@@ -189,3 +191,5 @@
 ---
 
 *章节编号：01 | 计划篇幅：短 | 实际篇幅：概念铺垫，无代码示例*
+
+> [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息|下一章 →]]
```

## linux/Linux网络信息获取与概念/02_网络接口与链路层信息.md

```diff
--- original/linux/Linux网络信息获取与概念/02_网络接口与链路层信息.md
+++ updated/linux/Linux网络信息获取与概念/02_网络接口与链路层信息.md
@@ -7,6 +7,8 @@
 source_project: linux-network-info-concepts
 ---
 # 网络接口与链路层信息
+
+> [[linux/Linux网络信息获取与概念/01_网络信息查询概览与工具链|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/03_IP地址与子网信息|下一章 →]]
 
 ## 从"物理连接"到"数据帧"——链路层到底负责什么
 
@@ -675,3 +677,5 @@
 ---
 
 *章节编号：02 | 计划篇幅：中 | 实际篇幅：概念 + 命令详解 + 排查实践*
+
+> [[linux/Linux网络信息获取与概念/01_网络信息查询概览与工具链|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/03_IP地址与子网信息|下一章 →]]
```

## linux/Linux网络信息获取与概念/03_IP地址与子网信息.md

```diff
--- original/linux/Linux网络信息获取与概念/03_IP地址与子网信息.md
+++ updated/linux/Linux网络信息获取与概念/03_IP地址与子网信息.md
@@ -7,6 +7,8 @@
 source_project: linux-network-info-concepts
 ---
 # IP 地址与子网信息
+
+> [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/04_路由表信息|下一章 →]]
 
 如果说 MAC 地址是网卡的"身份证"，那 IP 地址就是它在网络中的"门牌号"。没有 IP，数据包就不知道该往哪送——这个门牌号是怎么编排的，Linux 上又该怎么查，就是本章要回答的问题。
 
@@ -529,3 +531,5 @@
 ### 下章预告
 
 IP 配好了，数据包怎么知道下一步往哪里送？这就是**路由表**的工作。下一章我们学 `ip route`——查看路由表、理解默认网关、模拟路由决策，并解决"为什么上不了网"这类最常见问题。
+
+> [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/04_路由表信息|下一章 →]]
```

## linux/Linux网络信息获取与概念/04_路由表信息.md

```diff
--- original/linux/Linux网络信息获取与概念/04_路由表信息.md
+++ updated/linux/Linux网络信息获取与概念/04_路由表信息.md
@@ -7,6 +7,8 @@
 source_project: linux-network-info-concepts
 ---
 # 路由表信息
+
+> [[linux/Linux网络信息获取与概念/03_IP地址与子网信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息|下一章 →]]
 
 ## 引子：数据包出了本机，下一步去哪？
 
@@ -481,3 +483,5 @@
 ---
 
 *章节编号：04 | 计划篇幅：中 | 实战笔记*
+
+> [[linux/Linux网络信息获取与概念/03_IP地址与子网信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息|下一章 →]]
```

## linux/Linux网络信息获取与概念/05_DNS解析与域名信息.md

```diff
--- original/linux/Linux网络信息获取与概念/05_DNS解析与域名信息.md
+++ updated/linux/Linux网络信息获取与概念/05_DNS解析与域名信息.md
@@ -7,6 +7,8 @@
 source_project: linux-network-info-concepts
 ---
 # DNS 解析与域名信息
+
+> [[linux/Linux网络信息获取与概念/04_路由表信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/06_ARP与邻居发现|下一章 →]]
 
 当你输入 `baidu.com` 并按下回车，浏览器需要找到这个域名对应的 IP 地址才能建立连接。这个从"域名"到"IP"的转换过程，就是 **DNS 解析（Domain Name System resolution）**。它是互联网通信的第一步——如果这一步失败，你连不上任何网站，而 `ping` 和 `ip addr` 看到的网络配置可能完全正常。
 
@@ -885,3 +887,5 @@
 ---
 
 *章节编号：05 | 计划篇幅：长 | 实际篇幅：实战笔记（概念 + 命令操作）*
+
+> [[linux/Linux网络信息获取与概念/04_路由表信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/06_ARP与邻居发现|下一章 →]]
```

## linux/Linux网络信息获取与概念/06_ARP与邻居发现.md

```diff
--- original/linux/Linux网络信息获取与概念/06_ARP与邻居发现.md
+++ updated/linux/Linux网络信息获取与概念/06_ARP与邻居发现.md
@@ -7,6 +7,8 @@
 source_project: linux-network-info-concepts
 ---
 # ARP 与邻居发现
+
+> [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息|下一章 →]]
 
 ## 从一个问题开始
 
@@ -412,3 +414,5 @@
 ---
 
 *章节编号：06 | 计划篇幅：短 | 代码示例：有*
+
+> [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息|下一章 →]]
```

## linux/Linux网络信息获取与概念/07_Socket连接与传输层信息.md

```diff
--- original/linux/Linux网络信息获取与概念/07_Socket连接与传输层信息.md
+++ updated/linux/Linux网络信息获取与概念/07_Socket连接与传输层信息.md
@@ -7,6 +7,8 @@
 source_project: linux-network-info-concepts
 ---
 # Socket 连接与传输层信息
+
+> [[linux/Linux网络信息获取与概念/06_ARP与邻居发现|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/08_无线网络信息|下一章 →]]
 
 前六章我们从链路层一路走到网络层，看过了 MAC 地址、IP 地址、路由表和邻居表。现在终于到达传输层——所有网络通信的"最后一公里"交付环节。本章的核心问题是：**操作系统如何管理成千上万的网络连接？怎样快速查看端口监听情况、定位连接异常？**
 
@@ -560,3 +562,5 @@
 ---
 
 *章节编号：07 | 计划篇幅：中 | 实际篇幅：含多个代码示例和概念图示*
+
+> [[linux/Linux网络信息获取与概念/06_ARP与邻居发现|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/08_无线网络信息|下一章 →]]
```

## linux/Linux网络信息获取与概念/08_无线网络信息.md

```diff
--- original/linux/Linux网络信息获取与概念/08_无线网络信息.md
+++ updated/linux/Linux网络信息获取与概念/08_无线网络信息.md
@@ -7,6 +7,8 @@
 source_project: linux-network-info-concepts
 ---
 # 无线网络信息
+
+> [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/09_网络监控与统计|下一章 →]]
 
 ## 从有线到无线：多了什么
 
@@ -411,3 +413,5 @@
 ### 下章预告
 
 下一章从无线切换到**网络监控与统计**——你会学到用 `iftop` 按连接查实时带宽、用 `nethogs` 揪出哪个进程在偷流量、以及用 `vnstat` 查看历史流量趋势。这些工具让你从"有没有网"进到"网在干什么"的层面。
+
+> [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/09_网络监控与统计|下一章 →]]
```

## linux/Linux网络信息获取与概念/09_网络监控与统计.md

```diff
--- original/linux/Linux网络信息获取与概念/09_网络监控与统计.md
+++ updated/linux/Linux网络信息获取与概念/09_网络监控与统计.md
@@ -7,6 +7,8 @@
 source_project: linux-network-info-concepts
 ---
 # 网络监控与统计
+
+> [[linux/Linux网络信息获取与概念/08_无线网络信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/10_抓包与协议分析基础|下一章 →]]
 
 ## 从"通不通"到"用多少"
 
@@ -666,3 +668,5 @@
 ---
 
 *章节编号：09 | 计划篇幅：中 | 覆盖工具：iftop / nload / nethogs / bmon / ethtool -S / vnstat / /proc/net/dev*
+
+> [[linux/Linux网络信息获取与概念/08_无线网络信息|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/10_抓包与协议分析基础|下一章 →]]
```

## linux/Linux网络信息获取与概念/10_抓包与协议分析基础.md

```diff
--- original/linux/Linux网络信息获取与概念/10_抓包与协议分析基础.md
+++ updated/linux/Linux网络信息获取与概念/10_抓包与协议分析基础.md
@@ -7,6 +7,8 @@
 source_project: linux-network-info-concepts
 ---
 # 抓包与协议分析基础
+
+> [[linux/Linux网络信息获取与概念/09_网络监控与统计|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/11_网络查询命令速查表|下一章 →]]
 
 前面九章我们一直在用各种命令"读"网络信息——读路由表、读连接状态、读 DNS 记录。但有一个更本质的方式：**直接看网线上跑的数据包**。这就是抓包（packet capture）。
 
@@ -603,3 +605,5 @@
 ---
 
 *章节编号：10 | 计划篇幅：中 | 实际篇幅：实战操作 + 概念解读，全篇含代码示例*
+
+> [[linux/Linux网络信息获取与概念/09_网络监控与统计|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[linux/Linux网络信息获取与概念/11_网络查询命令速查表|下一章 →]]
```

## linux/Linux网络信息获取与概念/11_网络查询命令速查表.md

```diff
--- original/linux/Linux网络信息获取与概念/11_网络查询命令速查表.md
+++ updated/linux/Linux网络信息获取与概念/11_网络查询命令速查表.md
@@ -9,6 +9,8 @@
 
 # 网络查询命令速查表
 
+> [[linux/Linux网络信息获取与概念/10_抓包与协议分析基础|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]]
+
 > 不想读整章？按需查命令。每条命令末尾标注了详解章节。
 
 ---
@@ -17,35 +19,35 @@
 
 | 想查什么 | 执行这条命令 | 详解 |
 |---------|-------------|------|
-| 网卡是否在线 | `ip link show eth0` | [[02_网络接口与链路层信息\|第二章]] |
-| 所有网卡简要状态 | `ip -br link show` | [[02_网络接口与链路层信息\|第二章]] |
-| 我的 IP 地址 | `ip -br addr show` | [[03_IP地址与子网信息\|第三章]] |
-| 指定网卡的 IP | `ip addr show eth0` | [[03_IP地址与子网信息\|第三章]] |
-| 默认网关 | `ip route show default` | [[04_路由表信息\|第四章]] |
-| 到某 IP 走哪条路 | `ip route get 8.8.8.8` | [[04_路由表信息\|第四章]] |
-| DNS 解析结果 | `dig +short example.com` | [[05_DNS解析与域名信息\|第五章]] |
-| 反向 DNS (IP→域名) | `dig -x 8.8.8.8 +short` | [[05_DNS解析与域名信息\|第五章]] |
-| 当前 DNS 服务器 | `resolvectl status` | [[05_DNS解析与域名信息\|第五章]] |
-| 哪些端口在监听 | `ss -tulnp` | [[07_Socket连接与传输层信息\|第七章]] |
-| 某端口被谁占用 | `ss -tulnp \| grep :80` | [[07_Socket连接与传输层信息\|第七章]] |
-| 所有 TCP 连接概览 | `ss -tanp` | [[07_Socket连接与传输层信息\|第七章]] |
-| TCP 连接状态统计 | `ss -s` | [[07_Socket连接与传输层信息\|第七章]] |
-| 某 IP 的 MAC 地址 | `ip neigh show \| grep 192.168.1.1` | [[06_ARP与邻居发现\|第六章]] |
-| 邻居表（ARP）概况 | `ip neigh show` | [[06_ARP与邻居发现\|第六章]] |
-| 网卡驱动和固件 | `ethtool -i eth0` | [[02_网络接口与链路层信息\|第二章]] |
-| 网卡协商速率 | `ethtool eth0` | [[02_网络接口与链路层信息\|第二章]] |
-| 网卡错误统计 | `ethtool -S eth0 \| grep -iE 'err\|drop\|crc'` | [[02_网络接口与链路层信息\|第二章]] |
-| 收发数据量统计 | `ip -s link show eth0` | [[02_网络接口与链路层信息\|第二章]] |
-| 实时带宽（按连接） | `iftop -i eth0 -n` | [[09_网络监控与统计\|第九章]] |
-| 实时带宽（总览） | `nload eth0` | [[09_网络监控与统计\|第九章]] |
-| 哪个进程在跑流量 | `nethogs eth0` | [[09_网络监控与统计\|第九章]] |
-| 历史流量统计 | `vnstat -i eth0 -m` | [[09_网络监控与统计\|第九章]] |
-| WiFi 连接状态 | `iw dev wlan0 link` | [[08_无线网络信息\|第八章]] |
-| WiFi 信号强度 | `iw dev wlan0 link \| grep signal` | [[08_无线网络信息\|第八章]] |
-| 扫描附近 WiFi | `iw dev wlan0 scan \| grep SSID` | [[08_无线网络信息\|第八章]] |
+| 网卡是否在线 | `ip link show eth0` | [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息\|第二章]] |
+| 所有网卡简要状态 | `ip -br link show` | [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息\|第二章]] |
+| 我的 IP 地址 | `ip -br addr show` | [[linux/Linux网络信息获取与概念/03_IP地址与子网信息\|第三章]] |
+| 指定网卡的 IP | `ip addr show eth0` | [[linux/Linux网络信息获取与概念/03_IP地址与子网信息\|第三章]] |
+| 默认网关 | `ip route show default` | [[linux/Linux网络信息获取与概念/04_路由表信息\|第四章]] |
+| 到某 IP 走哪条路 | `ip route get 8.8.8.8` | [[linux/Linux网络信息获取与概念/04_路由表信息\|第四章]] |
+| DNS 解析结果 | `dig +short example.com` | [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息\|第五章]] |
+| 反向 DNS (IP→域名) | `dig -x 8.8.8.8 +short` | [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息\|第五章]] |
+| 当前 DNS 服务器 | `resolvectl status` | [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息\|第五章]] |
+| 哪些端口在监听 | `ss -tulnp` | [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息\|第七章]] |
+| 某端口被谁占用 | `ss -tulnp \| grep :80` | [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息\|第七章]] |
+| 所有 TCP 连接概览 | `ss -tanp` | [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息\|第七章]] |
+| TCP 连接状态统计 | `ss -s` | [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息\|第七章]] |
+| 某 IP 的 MAC 地址 | `ip neigh show \| grep 192.168.1.1` | [[linux/Linux网络信息获取与概念/06_ARP与邻居发现\|第六章]] |
+| 邻居表（ARP）概况 | `ip neigh show` | [[linux/Linux网络信息获取与概念/06_ARP与邻居发现\|第六章]] |
+| 网卡驱动和固件 | `ethtool -i eth0` | [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息\|第二章]] |
+| 网卡协商速率 | `ethtool eth0` | [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息\|第二章]] |
+| 网卡错误统计 | `ethtool -S eth0 \| grep -iE 'err\|drop\|crc'` | [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息\|第二章]] |
+| 收发数据量统计 | `ip -s link show eth0` | [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息\|第二章]] |
+| 实时带宽（按连接） | `iftop -i eth0 -n` | [[linux/Linux网络信息获取与概念/09_网络监控与统计\|第九章]] |
+| 实时带宽（总览） | `nload eth0` | [[linux/Linux网络信息获取与概念/09_网络监控与统计\|第九章]] |
+| 哪个进程在跑流量 | `nethogs eth0` | [[linux/Linux网络信息获取与概念/09_网络监控与统计\|第九章]] |
+| 历史流量统计 | `vnstat -i eth0 -m` | [[linux/Linux网络信息获取与概念/09_网络监控与统计\|第九章]] |
+| WiFi 连接状态 | `iw dev wlan0 link` | [[linux/Linux网络信息获取与概念/08_无线网络信息\|第八章]] |
+| WiFi 信号强度 | `iw dev wlan0 link \| grep signal` | [[linux/Linux网络信息获取与概念/08_无线网络信息\|第八章]] |
+| 扫描附近 WiFi | `iw dev wlan0 scan \| grep SSID` | [[linux/Linux网络信息获取与概念/08_无线网络信息\|第八章]] |
 | 路由追踪 | `mtr -n example.com` | — |
-| 抓包 HTTP 流量 | `tcpdump -i eth0 port 80 -nn` | [[10_抓包与协议分析基础\|第十章]] |
-| JSON 格式输出（脚本用） | `ip -j addr show \| jq '.[]'` | [[02_网络接口与链路层信息\|第二章]] |
+| 抓包 HTTP 流量 | `tcpdump -i eth0 port 80 -nn` | [[linux/Linux网络信息获取与概念/10_抓包与协议分析基础\|第十章]] |
+| JSON 格式输出（脚本用） | `ip -j addr show \| jq '.[]'` | [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息\|第二章]] |
 
 ---
 
@@ -195,18 +197,20 @@
 
 | 章节 | 核心命令 | 适合这类问题 |
 |------|---------|------------|
-| [[01_网络信息查询概览与工具链\|第一章：概览与工具链]] | 概念 + 速查表 | 不知道该查哪层 |
-| [[02_网络接口与链路层信息\|第二章：接口与链路层]] | `ip link`、`ethtool` | 网卡/驱动/MTU/协商速率 |
-| [[03_IP地址与子网信息\|第三章：IP 与子网]] | `ip addr`、`ip -j` + jq | IP 配置/子网划分 |
-| [[04_路由表信息\|第四章：路由表]] | `ip route`、`ip rule` | 默认网关/路由冲突/策略路由 |
-| [[05_DNS解析与域名信息\|第五章：DNS]] | `dig`、`resolvectl`、`nslookup` | 域名解析/缓存/配置 |
-| [[06_ARP与邻居发现\|第六章：ARP/邻居]] | `ip neigh` | MAC 地址/ARP 表溢出 |
-| [[07_Socket连接与传输层信息\|第七章：Socket/传输层]] | `ss` | 端口占用/TCP 状态 |
-| [[08_无线网络信息\|第八章：无线网络]] | `iw`、`nmcli` | WiFi 信号/AP 扫描 |
-| [[09_网络监控与统计\|第九章：监控与统计]] | `iftop`、`nethogs`、`vnstat` | 带宽/流量/谁偷跑 |
-| [[10_抓包与协议分析基础\|第十章：抓包分析]] | `tcpdump` | 协议交互/性能瓶颈定位 |
-| **[[11_网络查询命令速查表\|附录：命令速查表]]** | **全文** | **忘了命令回来查** |
+| [[linux/Linux网络信息获取与概念/01_网络信息查询概览与工具链\|第一章：概览与工具链]] | 概念 + 速查表 | 不知道该查哪层 |
+| [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息\|第二章：接口与链路层]] | `ip link`、`ethtool` | 网卡/驱动/MTU/协商速率 |
+| [[linux/Linux网络信息获取与概念/03_IP地址与子网信息\|第三章：IP 与子网]] | `ip addr`、`ip -j` + jq | IP 配置/子网划分 |
+| [[linux/Linux网络信息获取与概念/04_路由表信息\|第四章：路由表]] | `ip route`、`ip rule` | 默认网关/路由冲突/策略路由 |
+| [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息\|第五章：DNS]] | `dig`、`resolvectl`、`nslookup` | 域名解析/缓存/配置 |
+| [[linux/Linux网络信息获取与概念/06_ARP与邻居发现\|第六章：ARP/邻居]] | `ip neigh` | MAC 地址/ARP 表溢出 |
+| [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息\|第七章：Socket/传输层]] | `ss` | 端口占用/TCP 状态 |
+| [[linux/Linux网络信息获取与概念/08_无线网络信息\|第八章：无线网络]] | `iw`、`nmcli` | WiFi 信号/AP 扫描 |
+| [[linux/Linux网络信息获取与概念/09_网络监控与统计\|第九章：监控与统计]] | `iftop`、`nethogs`、`vnstat` | 带宽/流量/谁偷跑 |
+| [[linux/Linux网络信息获取与概念/10_抓包与协议分析基础\|第十章：抓包分析]] | `tcpdump` | 协议交互/性能瓶颈定位 |
+| **[[linux/Linux网络信息获取与概念/11_网络查询命令速查表\|附录：命令速查表]]** | **全文** | **忘了命令回来查** |
 
 ---
 
 *本速查表属于 `linux-network-info-concepts` 项目附录，不替代各章详细讲解。*
+
+> [[linux/Linux网络信息获取与概念/10_抓包与协议分析基础|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]]
```

## linux/Linux网络信息获取与概念/_index.md

```diff
--- original/linux/Linux网络信息获取与概念/_index.md
+++ updated/linux/Linux网络信息获取与概念/_index.md
@@ -20,17 +20,17 @@
 
 | # | 章 | 说明 | 篇幅 |
 |---|-----|------|------|
-| 1 | [[01_网络信息查询概览与工具链]] | 分层模型、iproute2 vs net-tools、查询速查表、通用排查思路 | 短 |
-| 2 | [[02_网络接口与链路层信息]] | MAC 地址、MTU、`ip link`、`ethtool`、JSON 输出 | 中 |
-| 3 | [[03_IP地址与子网信息]] | IPv4 结构、CIDR、特殊地址、`ip addr`、`ip -j` + jq | 中 |
-| 4 | [[04_路由表信息]] | 直连/静态/动态路由、最长前缀匹配、`ip route`、策略路由 | 中 |
-| 5 | [[05_DNS解析与域名信息]] | 解析流程、记录类型、配置文件体系、systemd-resolved、`dig` | 长 |
-| 6 | [[06_ARP与邻居发现]] | ARP 协议、邻居状态机、`ip neigh`、NDP、表溢出排障 | 短 |
-| 7 | [[07_Socket连接与传输层信息]] | TCP/UDP 协议、TCP 状态机、`ss` 命令、Recv-Q/Send-Q | 中 |
-| 8 | [[08_无线网络信息]] | `iw`、`nmcli`、信号质量 dBm、AP 扫描 | 短 |
-| 9 | [[09_网络监控与统计]] | `iftop`、`nload`、`nethogs`、`bmon`、`ethtool -S`、`vnstat` | 中 |
-| 10 | [[10_抓包与协议分析基础]] | `tcpdump`、BPF 过滤表达式、报文解读、抓包存储 | 中 |
-| * | [[11_网络查询命令速查表\|附录：命令速查表]] | 一句话速查、场景链式排查、输出解读、格式选项 | 参考 |
+| 1 | [[linux/Linux网络信息获取与概念/01_网络信息查询概览与工具链\|01_网络信息查询概览与工具链]] | 分层模型、iproute2 vs net-tools、查询速查表、通用排查思路 | 短 |
+| 2 | [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息\|02_网络接口与链路层信息]] | MAC 地址、MTU、`ip link`、`ethtool`、JSON 输出 | 中 |
+| 3 | [[linux/Linux网络信息获取与概念/03_IP地址与子网信息\|03_IP地址与子网信息]] | IPv4 结构、CIDR、特殊地址、`ip addr`、`ip -j` + jq | 中 |
+| 4 | [[linux/Linux网络信息获取与概念/04_路由表信息\|04_路由表信息]] | 直连/静态/动态路由、最长前缀匹配、`ip route`、策略路由 | 中 |
+| 5 | [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息\|05_DNS解析与域名信息]] | 解析流程、记录类型、配置文件体系、systemd-resolved、`dig` | 长 |
+| 6 | [[linux/Linux网络信息获取与概念/06_ARP与邻居发现\|06_ARP与邻居发现]] | ARP 协议、邻居状态机、`ip neigh`、NDP、表溢出排障 | 短 |
+| 7 | [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息\|07_Socket连接与传输层信息]] | TCP/UDP 协议、TCP 状态机、`ss` 命令、Recv-Q/Send-Q | 中 |
+| 8 | [[linux/Linux网络信息获取与概念/08_无线网络信息\|08_无线网络信息]] | `iw`、`nmcli`、信号质量 dBm、AP 扫描 | 短 |
+| 9 | [[linux/Linux网络信息获取与概念/09_网络监控与统计\|09_网络监控与统计]] | `iftop`、`nload`、`nethogs`、`bmon`、`ethtool -S`、`vnstat` | 中 |
+| 10 | [[linux/Linux网络信息获取与概念/10_抓包与协议分析基础\|10_抓包与协议分析基础]] | `tcpdump`、BPF 过滤表达式、报文解读、抓包存储 | 中 |
+| * | [[linux/Linux网络信息获取与概念/11_网络查询命令速查表\|附录：命令速查表]] | 一句话速查、场景链式排查、输出解读、格式选项 | 参考 |
 
 ---
 
@@ -45,16 +45,16 @@
 ### 按排查场景跳读
 | 遇到的问题 | 直接查阅章节 |
 |-----------|-------------|
-| 网卡不亮/连不上 | [[02_网络接口与链路层信息\|第二章]] |
-| 上不了网（IP 配置） | [[03_IP地址与子网信息\|第三章]] |
-| 上不了网（路由问题） | [[04_路由表信息\|第四章]] |
-| 域名解析失败 | [[05_DNS解析与域名信息\|第五章]] |
-| 端口被占用/连接异常 | [[07_Socket连接与传输层信息\|第七章]] |
-| 内网机器不通 | [[06_ARP与邻居发现\|第六章]] |
-| WiFi 信号差 | [[08_无线网络信息\|第八章]] |
-| 带宽跑满/谁在偷流量 | [[09_网络监控与统计\|第九章]] |
-| 想抓包看协议细节 | [[10_抓包与协议分析基础\|第十章]] |
-| 忘了命令怎么敲 | [[11_网络查询命令速查表\|命令速查表]] |
+| 网卡不亮/连不上 | [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息\|第二章]] |
+| 上不了网（IP 配置） | [[linux/Linux网络信息获取与概念/03_IP地址与子网信息\|第三章]] |
+| 上不了网（路由问题） | [[linux/Linux网络信息获取与概念/04_路由表信息\|第四章]] |
+| 域名解析失败 | [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息\|第五章]] |
+| 端口被占用/连接异常 | [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息\|第七章]] |
+| 内网机器不通 | [[linux/Linux网络信息获取与概念/06_ARP与邻居发现\|第六章]] |
+| WiFi 信号差 | [[linux/Linux网络信息获取与概念/08_无线网络信息\|第八章]] |
+| 带宽跑满/谁在偷流量 | [[linux/Linux网络信息获取与概念/09_网络监控与统计\|第九章]] |
+| 想抓包看协议细节 | [[linux/Linux网络信息获取与概念/10_抓包与协议分析基础\|第十章]] |
+| 忘了命令怎么敲 | [[linux/Linux网络信息获取与概念/11_网络查询命令速查表\|命令速查表]] |
 
 ---
 
@@ -75,9 +75,9 @@
 
 ## 相关笔记
 
-- [[linux/linux如何修改网络信息]] - 网络配置**修改**（Netplan、NetworkManager），与本笔记互补
-- [[linux/linux常用命令/Linux 网络诊断与排障]] - 网络排障诊断命令速查
-- [[linux/linux MOC]] - Linux 学习笔记总索引
+- [[linux/linux如何修改网络信息|linux如何修改网络信息]] - 网络配置**修改**（Netplan、NetworkManager），与本笔记互补
+- [[linux/linux常用命令/Linux 网络诊断与排障|Linux 网络诊断与排障]] - 网络排障诊断命令速查
+- [[linux/linux MOC|linux MOC]] - Linux 学习笔记总索引
 
 ---
 
```

## linux/Ubuntu Server SSH 配置指南.md

```diff
--- original/linux/Ubuntu Server SSH 配置指南.md
+++ updated/linux/Ubuntu Server SSH 配置指南.md
@@ -1,4 +1,5 @@
 ---
+title: Ubuntu Server SSH 配置指南
 tags: [linux, ssh, ubuntu-server, 运维]
 created: 2026-03-02
 updated: 2026-03-02
@@ -202,8 +203,8 @@
 > （此处记录个人学习心得，更新时会被保留）
 
 ## 相关文档
-- [[linux MOC]] - Linux 学习笔记索引
-- [[Ubuntu Server 安装教程]] - Ubuntu Server 安装指南
+- [[linux/linux MOC|linux MOC]] - Linux 学习笔记索引
+- [[linux/linux系统安装教程/Ubuntu Server 安装教程|Ubuntu Server 安装教程]] - Ubuntu Server 安装指南
 
 ## 参考资料
 - [Ubuntu Server OpenSSH 官方文档](https://ubuntu.com/server/docs/openssh-server)
```

## linux/Ubuntu curl SSL连接问题排查.md

```diff
--- original/linux/Ubuntu curl SSL连接问题排查.md
+++ updated/linux/Ubuntu curl SSL连接问题排查.md
@@ -1,4 +1,5 @@
 ---
+title: Ubuntu curl SSL 连接问题排查
 tags: [linux, ubuntu, 网络, 旁路由, ssl, 故障排查]
 created: 2026-03-29
 updated: 2026-03-29
@@ -171,7 +172,7 @@
 ```
 
 > [!info] 📚 相关知识
-> 详见 [[软路由教程/旁路由原理详解##MASQUERADE 是什么？为什么要加？]]
+> 详见 [[软路由教程/旁路由原理详解#MASQUERADE 是什么？为什么要加？|旁路由原理详解 · MASQUERADE 是什么？为什么要加？]]
 
 ---
 
@@ -290,7 +291,7 @@
 ```
 
 > [!info] 📚 参考资料
-> 详见 [[linux如何修改网络信息]]
+> 详见 [[linux/linux如何修改网络信息|linux如何修改网络信息]]
 
 ---
 
@@ -329,9 +330,9 @@
 
 | 概念 | 关系 | 说明 |
 |------|------|------|
-| [[软路由教程/旁路由原理详解]] | 根本原理 | 理解旁路由和非对称路由 |
-| [[linux如何修改网络信息]] | 网络配置 | 修改 Ubuntu 网关设置 |
-| [[软路由教程/iStoreOS爬梯配置指南]] | 代理配置 | 旁路由代理软件配置 |
+| [[软路由教程/旁路由原理详解\|旁路由原理详解]] | 根本原理 | 理解旁路由和非对称路由 |
+| [[linux/linux如何修改网络信息\|linux如何修改网络信息]] | 网络配置 | 修改 Ubuntu 网关设置 |
+| [[软路由教程/iStoreOS爬梯配置指南\|iStoreOS爬梯配置指南]] | 代理配置 | 旁路由代理软件配置 |
 
 ## 个人笔记
 
@@ -339,10 +340,10 @@
 > （此处记录个人学习心得，更新时会被保留）
 
 ## 相关文档
-- [[linux MOC]] - Linux 学习笔记索引
-- [[软路由教程/旁路由原理详解]]
-- [[linux如何修改网络信息]]
-- [[软路由教程/iStoreOS爬梯配置指南]]
+- [[linux/linux MOC|linux MOC]] - Linux 学习笔记索引
+- [[软路由教程/旁路由原理详解|旁路由原理详解]]
+- [[linux/linux如何修改网络信息|linux如何修改网络信息]]
+- [[软路由教程/iStoreOS爬梯配置指南|iStoreOS爬梯配置指南]]
 
 ## 参考资料
 
```

## linux/Ubuntu服务器配置代理与Docker出网/01_总览与方案选型.md

```diff
--- original/linux/Ubuntu服务器配置代理与Docker出网/01_总览与方案选型.md
+++ updated/linux/Ubuntu服务器配置代理与Docker出网/01_总览与方案选型.md
@@ -13,7 +13,7 @@
 source_project: ubuntu-server-proxy-docker
 ---
 
-> [[README|🏠 首页]] · [[02_安装mihomo内核|下一章 →]]
+> [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]] · [[linux/Ubuntu服务器配置代理与Docker出网/02_安装mihomo内核|下一章 →]]
 
 # 第 1 章：总览与方案选型
 
@@ -96,9 +96,9 @@
 
 本笔记与项目里三篇既有笔记互补，概念可交叉阅读：
 
-- [[docker/docker进行代理]] — 宿主机已有 Clash 时，Docker 容器如何走代理[^c1-5]
-- [[docker/镜像加速器vs代理-概念对比]] — 加速器与代理的定位区别，避免混淆
-- [[外网如何使用代理进行翻墙]] — 代理鉴权（`authentication`）与安全注意[^c1-6]
+- [[docker/docker进行代理|docker进行代理]] — 宿主机已有 Clash 时，Docker 容器如何走代理[^c1-5]
+- [[docker/镜像加速器vs代理-概念对比|镜像加速器vs代理-概念对比]] — 加速器与代理的定位区别，避免混淆
+- [[外网如何使用代理进行翻墙|外网如何使用代理进行翻墙]] — 代理鉴权（`authentication`）与安全注意[^c1-6]
 
 ---
 
@@ -117,7 +117,7 @@
 [^c1-2]: 素材来源 S5：mihomo 官方 systemd 示例，`Restart=always` 崩溃自愈 — <https://wiki.metacubex.one/en/start/>
 [^c1-3]: 素材来源 S4：mihomo 官方 inbound 文档，`mixed-port` 同时提供 HTTP 与 SOCKS5 — <https://wiki.metacubex.one/en/config/inbound/>
 [^c1-4]: 素材来源 S3/S2：`proxy-providers` 订阅导入；sing-box 需转换 — <https://wiki.metacubex.one/en/config/proxy-providers/>
-[^c1-5]: 素材来源 S12：既有笔记《docker进行代理》，容器用宿主机 IP 而非 127.0.0.1 — [[docker/docker进行代理]]
+[^c1-5]: 素材来源 S12：既有笔记《docker进行代理》，容器用宿主机 IP 而非 127.0.0.1 — [[docker/docker进行代理|docker进行代理]]
 [^c1-6]: 素材来源 S4/S2：入站暴露公网需加 `authentication` — <https://wiki.metacubex.one/en/config/general/>
 
-> [[README|🏠 首页]] · [[02_安装mihomo内核|下一章 →]]
+> [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]] · [[linux/Ubuntu服务器配置代理与Docker出网/02_安装mihomo内核|下一章 →]]
```

## linux/Ubuntu服务器配置代理与Docker出网/02_安装mihomo内核.md

```diff
--- original/linux/Ubuntu服务器配置代理与Docker出网/02_安装mihomo内核.md
+++ updated/linux/Ubuntu服务器配置代理与Docker出网/02_安装mihomo内核.md
@@ -13,7 +13,7 @@
 source_project: ubuntu-server-proxy-docker
 ---
 
-> [[01_总览与方案选型|← 上一章]] · [[README|🏠 首页]] · [[03_配置config.yaml|下一章 →]]
+> [[linux/Ubuntu服务器配置代理与Docker出网/01_总览与方案选型|← 上一章]] · [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]] · [[linux/Ubuntu服务器配置代理与Docker出网/03_配置config.yaml|下一章 →]]
 
 # 第 2 章：安装 mihomo 内核
 
@@ -170,4 +170,4 @@
 [^c2-s1]: mihomo 官方 GitHub Releases（内核二进制下载）— https://github.com/MetaCubeX/mihomo/releases
 [^c2-s5]: mihomo 官方文档·systemd 服务示例 — https://wiki.metacubex.one/start/
 
-> [[01_总览与方案选型|← 上一章]] · [[README|🏠 首页]] · [[03_配置config.yaml|下一章 →]]
+> [[linux/Ubuntu服务器配置代理与Docker出网/01_总览与方案选型|← 上一章]] · [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]] · [[linux/Ubuntu服务器配置代理与Docker出网/03_配置config.yaml|下一章 →]]
```

## linux/Ubuntu服务器配置代理与Docker出网/03_配置config.yaml.md

```diff
--- original/linux/Ubuntu服务器配置代理与Docker出网/03_配置config.yaml.md
+++ updated/linux/Ubuntu服务器配置代理与Docker出网/03_配置config.yaml.md
@@ -13,7 +13,7 @@
 source_project: ubuntu-server-proxy-docker
 ---
 
-> [[02_安装mihomo内核|← 上一章]] · [[README|🏠 首页]] · [[04_系统级代理接管|下一章 →]]
+> [[linux/Ubuntu服务器配置代理与Docker出网/02_安装mihomo内核|← 上一章]] · [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]] · [[linux/Ubuntu服务器配置代理与Docker出网/04_系统级代理接管|下一章 →]]
 
 # 第 3 章：配置 config.yaml
 
@@ -52,7 +52,7 @@
 为什么要同时开？因为 Docker 容器访问宿主机时走的是 **docker0 网桥**，源地址是网桥网段的 IP（如 `172.17.0.1`），**不是** `127.0.0.1`。只有 `allow-lan: true` 且 `bind-address: "*"` 时，mihomo 才愿意接受来自 docker0 网桥的连接。换句话说：`allow-lan` 决定「允不允许别人进」，`bind-address` 决定「门开在哪些墙」[^c3-1][^c3-2]。
 
 > [!warning] 安全警告
-> 一旦 `bind-address: "*"`，如果你的服务器有公网 IP，代理端口对公网也是开放的。**HTTP/SOCKS 明文代理被公网扫描到后极易被劫持做跳板**。如果服务器暴露在公网，务必在顶层加 `authentication`（用户名+密码），或者用 ufw 只放行内网来源（`ufw allow from 192.168.0.0/16 to any port 7890 proto tcp`）。不推荐为图省事直接公网开放代理端口[^c3-1]（可对照既有笔记 [[外网如何使用代理进行翻墙]] 里的 Clash 认证部分）。
+> 一旦 `bind-address: "*"`，如果你的服务器有公网 IP，代理端口对公网也是开放的。**HTTP/SOCKS 明文代理被公网扫描到后极易被劫持做跳板**。如果服务器暴露在公网，务必在顶层加 `authentication`（用户名+密码），或者用 ufw 只放行内网来源（`ufw allow from 192.168.0.0/16 to any port 7890 proto tcp`）。不推荐为图省事直接公网开放代理端口[^c3-1]（可对照既有笔记 [[外网如何使用代理进行翻墙|外网如何使用代理进行翻墙]] 里的 Clash 认证部分）。
 
 > [!tip] 大白话：allow-lan 像「门禁开放」
 > 默认门禁只放行自己人（127.0.0.1）；`allow-lan: true` 是把公司访客也放进来（局域网设备）；`bind-address: "*"` 则是把所有大门（所有网卡 IP）都装上这套门禁。Docker 容器走的是后门（docker0 网桥），不开后门它们就进不来——但门全开了，小偷（公网扫描）也可能进来，所以要加锁（authentication）或拉警戒线（ufw）。
@@ -199,4 +199,4 @@
 [^c3-2]: 素材来源 S4：mihomo 官方文档 inbound（mixed-port / port / socks-port；`listen: 0.0.0.0` 明文代理安全警告）— <https://wiki.metacubex.one/en/config/inbound/>
 [^c3-3]: 素材来源 S3：mihomo 官方文档 proxy-providers（type / url / path / interval / health-check；SAFE_PATHS；filter / exclude-filter / exclude-type）— <https://wiki.metacubex.one/en/config/proxy-providers/>
 
-> [[02_安装mihomo内核|← 上一章]] · [[README|🏠 首页]] · [[04_系统级代理接管|下一章 →]]
+> [[linux/Ubuntu服务器配置代理与Docker出网/02_安装mihomo内核|← 上一章]] · [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]] · [[linux/Ubuntu服务器配置代理与Docker出网/04_系统级代理接管|下一章 →]]
```

## linux/Ubuntu服务器配置代理与Docker出网/04_系统级代理接管.md

```diff
--- original/linux/Ubuntu服务器配置代理与Docker出网/04_系统级代理接管.md
+++ updated/linux/Ubuntu服务器配置代理与Docker出网/04_系统级代理接管.md
@@ -13,7 +13,7 @@
 source_project: ubuntu-server-proxy-docker
 ---
 
-> [[03_配置config.yaml|← 上一章]] · [[README|🏠 首页]] · [[05_Docker走代理|下一章 →]]
+> [[linux/Ubuntu服务器配置代理与Docker出网/03_配置config.yaml|← 上一章]] · [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]] · [[linux/Ubuntu服务器配置代理与Docker出网/05_Docker走代理|下一章 →]]
 
 # 第 4 章：系统级代理接管
 
@@ -149,4 +149,4 @@
 [^c4-2]: apt-transport-http(1) — apt 手动页（S10）— <https://manpages.debian.org/stable/apt/apt-transport-http.1.en.html>
 [^c4-3]: git-config — http.proxy（S9）— <https://git-scm.com/docs/git-config>
 
-> [[03_配置config.yaml|← 上一章]] · [[README|🏠 首页]] · [[05_Docker走代理|下一章 →]]
+> [[linux/Ubuntu服务器配置代理与Docker出网/03_配置config.yaml|← 上一章]] · [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]] · [[linux/Ubuntu服务器配置代理与Docker出网/05_Docker走代理|下一章 →]]
```

## linux/Ubuntu服务器配置代理与Docker出网/05_Docker走代理.md

```diff
--- original/linux/Ubuntu服务器配置代理与Docker出网/05_Docker走代理.md
+++ updated/linux/Ubuntu服务器配置代理与Docker出网/05_Docker走代理.md
@@ -13,7 +13,7 @@
 source_project: ubuntu-server-proxy-docker
 ---
 
-> [[04_系统级代理接管|← 上一章]] · [[README|🏠 首页]] · [[06_验证清单与常见坑|下一章 →]]
+> [[linux/Ubuntu服务器配置代理与Docker出网/04_系统级代理接管|← 上一章]] · [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]] · [[linux/Ubuntu服务器配置代理与Docker出网/06_验证清单与常见坑|下一章 →]]
 
 # 第 5 章：Docker 走代理
 
@@ -208,6 +208,6 @@
 [^c5-1]: Docker Docs — Configure the Docker daemon to use a proxy. <https://docs.docker.com/engine/daemon/proxy/>
 [^c5-2]: Docker Docs — Configure proxy using the CLI. <https://docs.docker.com/engine/cli/proxy/>
 [^c5-3]: Docker Forums 社区讨论：容器内访问宿主机代理需用 docker0 网关 / host-gateway（结合既有笔记交叉验证）。
-[^c5-4]: 既有笔记 [[docker/docker进行代理]] — 宿主机已有 Clash 时，容器 HTTP_PROXY 要用宿主机 IP 而非 127.0.0.1。
-
-> [[04_系统级代理接管|← 上一章]] · [[README|🏠 首页]] · [[06_验证清单与常见坑|下一章 →]]
+[^c5-4]: 既有笔记 [[docker/docker进行代理|docker进行代理]] — 宿主机已有 Clash 时，容器 HTTP_PROXY 要用宿主机 IP 而非 127.0.0.1。
+
+> [[linux/Ubuntu服务器配置代理与Docker出网/04_系统级代理接管|← 上一章]] · [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]] · [[linux/Ubuntu服务器配置代理与Docker出网/06_验证清单与常见坑|下一章 →]]
```

## linux/Ubuntu服务器配置代理与Docker出网/06_验证清单与常见坑.md

```diff
--- original/linux/Ubuntu服务器配置代理与Docker出网/06_验证清单与常见坑.md
+++ updated/linux/Ubuntu服务器配置代理与Docker出网/06_验证清单与常见坑.md
@@ -13,7 +13,7 @@
 source_project: ubuntu-server-proxy-docker
 ---
 
-> [[05_Docker走代理|← 上一章]] · [[README|🏠 首页]]
+> [[linux/Ubuntu服务器配置代理与Docker出网/05_Docker走代理|← 上一章]] · [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]]
 
 # 第 6 章：验证清单与常见坑
 
@@ -136,6 +136,6 @@
 - 公网开放代理端口必须加 `authentication`；`external-controller` 永不暴露公网。
 - TUN/透明代理是后续扩展方向，能让不读环境变量的应用也走代理。
 
-至此六章全部完成。需要在真实服务器上从零落地时，第二章 → 第五章的顺序就是部署路径，本章则作为验收与排查手册。相关既有笔记可交叉参考：[[docker/docker进行代理]]、[[外网如何使用代理进行翻墙]]。
+至此六章全部完成。需要在真实服务器上从零落地时，第二章 → 第五章的顺序就是部署路径，本章则作为验收与排查手册。相关既有笔记可交叉参考：[[docker/docker进行代理|docker进行代理]]、[[外网如何使用代理进行翻墙|外网如何使用代理进行翻墙]]。
 
-> [[05_Docker走代理|← 上一章]] · [[README|🏠 首页]]
+> [[linux/Ubuntu服务器配置代理与Docker出网/05_Docker走代理|← 上一章]] · [[linux/Ubuntu服务器配置代理与Docker出网/README|🏠 首页]]
```

## linux/Ubuntu服务器配置代理与Docker出网/README.md

```diff
--- original/linux/Ubuntu服务器配置代理与Docker出网/README.md
+++ updated/linux/Ubuntu服务器配置代理与Docker出网/README.md
@@ -20,12 +20,12 @@
 
 ## 目录
 
-- [[01_总览与方案选型]] — 方案选型：为什么服务器端用 mihomo + 显式代理
-- [[02_安装mihomo内核]] — 下载安装 mihomo 二进制，并用 systemd 守护
-- [[03_配置config.yaml]] — 入站端口、订阅导入、节点分组与最小配置
-- [[04_系统级代理接管]] — 环境变量 / apt / git，让系统命令走代理
-- [[05_Docker走代理]] — daemon 拉镜像与容器内应用出网两条路径
-- [[06_验证清单与常见坑]] — 端到端验证清单与常见坑速查表
+- [[linux/Ubuntu服务器配置代理与Docker出网/01_总览与方案选型|01_总览与方案选型]] — 方案选型：为什么服务器端用 mihomo + 显式代理
+- [[linux/Ubuntu服务器配置代理与Docker出网/02_安装mihomo内核|02_安装mihomo内核]] — 下载安装 mihomo 二进制，并用 systemd 守护
+- [[linux/Ubuntu服务器配置代理与Docker出网/03_配置config.yaml|03_配置config.yaml]] — 入站端口、订阅导入、节点分组与最小配置
+- [[linux/Ubuntu服务器配置代理与Docker出网/04_系统级代理接管|04_系统级代理接管]] — 环境变量 / apt / git，让系统命令走代理
+- [[linux/Ubuntu服务器配置代理与Docker出网/05_Docker走代理|05_Docker走代理]] — daemon 拉镜像与容器内应用出网两条路径
+- [[linux/Ubuntu服务器配置代理与Docker出网/06_验证清单与常见坑|06_验证清单与常见坑]] — 端到端验证清单与常见坑速查表
 
 ## 学习路径
 
@@ -37,10 +37,10 @@
 
 ## 相关笔记
 
-- [[linux MOC]]
-- [[docker/docker进行代理]]
-- [[docker/镜像加速器vs代理-概念对比]]
-- [[外网如何使用代理进行翻墙]]
+- [[linux/linux MOC|linux MOC]]
+- [[docker/docker进行代理|docker进行代理]]
+- [[docker/镜像加速器vs代理-概念对比|镜像加速器vs代理-概念对比]]
+- [[外网如何使用代理进行翻墙|外网如何使用代理进行翻墙]]
 - [[linux/GitHub 国内网络连接超时解决方案/README|GitHub 国内网络连接超时解决方案]]
 
 ## 笔记信息
```

## linux/WSL-Windows子系统forLinux.md

```diff
--- original/linux/WSL-Windows子系统forLinux.md
+++ updated/linux/WSL-Windows子系统forLinux.md
@@ -1,4 +1,5 @@
 ---
+title: WSL (Windows Subsystem for Linux)
 tags: [wsl, windows, linux, 开发环境, 虚拟化]
 created: 2026-03-29
 updated: 2026-03-29
@@ -230,7 +231,7 @@
 ```
 
 > [!tip] 相关文档
-> 详细的 Docker 安装配置见 [[../docker/Windows-DockerDesktop安装指南-国内网络版]]
+> 详细的 Docker 安装配置见 [[docker/Windows-DockerDesktop安装指南-国内网络版|Windows-DockerDesktop安装指南-国内网络版]]
 
 ---
 
@@ -312,7 +313,7 @@
 
 | 概念 | 关系 |
 |------|------|
-| [[../docker/Windows-DockerDesktop安装指南-国内网络版]] | Docker Desktop 依赖 WSL 2 运行 Linux 容器 |
+| [[docker/Windows-DockerDesktop安装指南-国内网络版\|Windows-DockerDesktop安装指南-国内网络版]] | Docker Desktop 依赖 WSL 2 运行 Linux 容器 |
 | 虚拟机 (VM) | WSL 2 使用轻量级虚拟机，但比传统 VM 更轻量 |
 | Hyper-V | WSL 2 底层使用 Hyper-V 技术 |
 | Windows Terminal | 推荐的 WSL 终端工具 |
@@ -350,7 +351,7 @@
 ---
 
 ## 相关文档
-- [[linux MOC]] - Linux 学习笔记索引
+- [[linux/linux MOC|linux MOC]] - Linux 学习笔记索引
 
 ## 个人笔记
 
```

## linux/cpu的线程和内核.md

```diff
--- original/linux/cpu的线程和内核.md
+++ updated/linux/cpu的线程和内核.md
@@ -1,6 +1,8 @@
 ---
+title: CPU 核心与线程
+created: 2026-02-01
+updated: 2026-07-28
 tags: [linux]
-updated: 2026-07-28
 ---
 
 # CPU 核心与线程
@@ -170,5 +172,5 @@
 | 2026-07-28 | 丰富「物理核心」和「逻辑线程」概念解释，加入工人/流水线类比；新增「综合能力表现：8核16线程实例」章节；新增「虚拟机中的CPU配置」章节，包含 vCPU 三要素和宿主机资源映射 |
 
 ## 相关文档
-- [[linux MOC]] - Linux 学习笔记索引
-- [[linux磁盘相关的知识]] | [[linux的LVM管理]]
+- [[linux/linux MOC|linux MOC]] - Linux 学习笔记索引
+- [[linux/linux磁盘相关的知识|linux磁盘相关的知识]] | [[linux/linux的LVM管理|linux的LVM管理]]
```

## linux/linux MOC.md

```diff
--- original/linux/linux MOC.md
+++ updated/linux/linux MOC.md
@@ -1,7 +1,7 @@
 ---
 title: Linux 学习笔记 MOC
 created: 2026-04-06
-updated: 2026-09-18
+updated: 2026-12-27
 tags: [linux, moc, 索引]
 ---
 
@@ -18,55 +18,55 @@
 
 | 笔记                         | 说明                               |
 | -------------------------- | -------------------------------- |
-| [[Ubuntu Server 安装教程]]     | Ubuntu Server 完整安装指南，包含分区、LVM 配置 |
-| [[linux系统安装教程/Debian安装教程]] | Debian 12 完整安装指南，含桌面/服务器/中文配置/安全加固 |
-| [[Ubuntu Server SSH 配置指南]] | SSH 远程连接配置，密钥认证最佳实践              |
-| [[Linux换源]]                | 国内镜像源配置，加速软件下载                   |
-| [[WSL-Windows子系统forLinux]] | Windows 内置 Linux 子系统使用指南         |
+| [[linux/linux系统安装教程/Ubuntu Server 安装教程\|Ubuntu Server 安装教程]]     | Ubuntu Server 完整安装指南，包含分区、LVM 配置 |
+| [[linux/linux系统安装教程/Debian安装教程\|Debian安装教程]] | Debian 12 完整安装指南，含桌面/服务器/中文配置/安全加固 |
+| [[linux/Ubuntu Server SSH 配置指南\|Ubuntu Server SSH 配置指南]] | SSH 远程连接配置，密钥认证最佳实践              |
+| [[linux/Linux换源\|Linux换源]]                | 国内镜像源配置，加速软件下载                   |
+| [[linux/WSL-Windows子系统forLinux\|WSL-Windows子系统forLinux]] | Windows 内置 Linux 子系统使用指南         |
 
 ### 磁盘与存储
 
 | 笔记 | 说明 |
 |------|------|
-| [[linux磁盘相关的知识]] | 磁盘分区、格式化、挂载基础 |
-| [[linux的LVM管理]] | LVM 逻辑卷管理，动态扩容 |
-| [[SMB挂载-00-总目录]] | **5 册系列**：把 Windows/NAS 共享挂到 Linux（协议选型 → 手动挂载 → 凭据与开机自动挂载 → 排错 → 容器内挂载） |
+| [[linux/linux磁盘相关的知识\|linux磁盘相关的知识]] | 磁盘分区、格式化、挂载基础 |
+| [[linux/linux的LVM管理\|linux的LVM管理]] | LVM 逻辑卷管理，动态扩容 |
+| [[linux/SMB挂载/SMB挂载-00-总目录\|SMB挂载-00-总目录]] | **5 册系列**：把 Windows/NAS 共享挂到 Linux（协议选型 → 手动挂载 → 凭据与开机自动挂载 → 排错 → 容器内挂载） |
 
 ### 常用命令参考
 
 | 笔记 | 说明 |
 |------|------|
-| [[Linux 常用命令速查索引]] | 命令主题索引，快速定位对应笔记 |
-| [[linux常用命令/Linux 文件与目录操作]] | ls、cp、mv、rm、find、tar 等文件操作 |
-| [[linux常用命令/Linux 文件内容查看与搜索]] | cat、less、grep 文件查看与搜索 |
-| [[linux常用命令/Linux 文本处理三剑客]] | sed、awk、cut、sort、uniq 文本处理 |
-| [[linux常用命令/Linux 进程管理与系统监控]] | ps、top、systemctl、journalctl |
-| [[linux常用命令/Linux 网络诊断与排障]] | ping、curl、ss、tcpdump 网络工具 |
-| [[linux常用命令/Linux 权限管理基础]] | chmod、chown、umask、特殊权限 |
-| [[linux常用命令/Linux 用户管理]] | useradd、passwd、sudo、用户组 |
-| [[linux常用命令/Linux 磁盘与存储管理]] | df、du、fdisk、mount |
-| [[linux常用命令/Linux 定时任务与自动化]] | crontab、systemd-timer、at |
-| [[linux常用命令/Linux 远程连接与文件传输]] | SSH、scp、rsync、端口转发 |
-| [[linux常用命令/Linux 系统信息与硬件管理]] | uname、lscpu、free、dmidecode |
-| [[linux常用命令/Linux 日志管理]] | journalctl、rsyslog、logrotate |
-| [[linux常用命令/Linux 软件包管理]] | apt、dnf、pacman 跨发行版 |
-| [[linux常用命令/Linux Shell 实用技巧]] | 管道、重定向、别名、一行命令 |
-| [[用命令文件下载（Linux-macOS）]] | curl/wget/aria2 命令行下载实战：续传/并发/校验/批量脚本 |
+| [[linux/linux常用命令/Linux 常用命令速查索引\|Linux 常用命令速查索引]] | 命令主题索引，快速定位对应笔记 |
+| [[linux/linux常用命令/Linux 文件与目录操作\|Linux 文件与目录操作]] | ls、cp、mv、rm、find、tar 等文件操作 |
+| [[linux/linux常用命令/Linux 文件内容查看与搜索\|Linux 文件内容查看与搜索]] | cat、less、grep 文件查看与搜索 |
+| [[linux/linux常用命令/Linux 文本处理三剑客\|Linux 文本处理三剑客]] | sed、awk、cut、sort、uniq 文本处理 |
+| [[linux/linux常用命令/Linux 进程管理与系统监控\|Linux 进程管理与系统监控]] | ps、top、systemctl、journalctl |
+| [[linux/linux常用命令/Linux 网络诊断与排障\|Linux 网络诊断与排障]] | ping、curl、ss、tcpdump 网络工具 |
+| [[linux/linux常用命令/Linux 权限管理基础\|Linux 权限管理基础]] | chmod、chown、umask、特殊权限 |
+| [[linux/linux常用命令/Linux 用户管理\|Linux 用户管理]] | useradd、passwd、sudo、用户组 |
+| [[linux/linux常用命令/Linux 磁盘与存储管理\|Linux 磁盘与存储管理]] | df、du、fdisk、mount |
+| [[linux/linux常用命令/Linux 定时任务与自动化\|Linux 定时任务与自动化]] | crontab、systemd-timer、at |
+| [[linux/linux常用命令/Linux 远程连接与文件传输\|Linux 远程连接与文件传输]] | SSH、scp、rsync、端口转发 |
+| [[linux/linux常用命令/Linux 系统信息与硬件管理\|Linux 系统信息与硬件管理]] | uname、lscpu、free、dmidecode |
+| [[linux/linux常用命令/Linux 日志管理\|Linux 日志管理]] | journalctl、rsyslog、logrotate |
+| [[linux/linux常用命令/Linux 软件包管理\|Linux 软件包管理]] | apt、dnf、pacman 跨发行版 |
+| [[linux/linux常用命令/Linux Shell 实用技巧\|Linux Shell 实用技巧]] | 管道、重定向、别名、一行命令 |
+| [[linux/用命令文件下载（Linux-macOS）\|用命令文件下载（Linux-macOS）]] | curl/wget/aria2 命令行下载实战：续传/并发/校验/批量脚本 |
 
 ### 系统基础
 
 | 笔记 | 说明 |
 |------|------|
-| [[cpu的线程和内核]] | CPU 核心与线程概念，性能监控 |
-| [[linux的文件权限]] | chmod、chown 权限管理 |
-| [[Linux的文件系统结构]] | FHS 目录标准，各目录用途与常用路径速查 |
+| [[linux/cpu的线程和内核\|cpu的线程和内核]] | CPU 核心与线程概念，性能监控 |
+| [[linux/linux的文件权限\|linux的文件权限]] | chmod、chown 权限管理 |
+| [[linux/Linux的文件系统结构\|Linux的文件系统结构]] | FHS 目录标准，各目录用途与常用路径速查 |
 
 ### 网络配置
 
 | 笔记 | 说明 |
 |------|------|
-| [[linux如何修改网络信息]] | Netplan 静态 IP、DHCP 配置 |
-| [[Ubuntu curl SSL连接问题排查]] | 旁路由环境 SSL 连接故障排查 |
+| [[linux/linux如何修改网络信息\|linux如何修改网络信息]] | Netplan 静态 IP、DHCP 配置 |
+| [[linux/Ubuntu curl SSL连接问题排查\|Ubuntu curl SSL连接问题排查]] | 旁路由环境 SSL 连接故障排查 |
 | [[linux/GitHub 国内网络连接超时解决方案/README\|GitHub 国内网络连接超时解决方案]] | 大陆网络拉取 GitHub 包超时解决方案 |
 | [[linux/Ubuntu服务器配置代理与Docker出网/README\|Ubuntu 服务器配置代理与 Docker 出网]] | Ubuntu Server 配置代理，命令行 / apt / git / Docker 走代理 |
 
@@ -94,17 +94,17 @@
 #### 1.1 Ubuntu Server 安装教程
 - **适用场景**：服务器部署、虚拟机安装
 - **关键点**：LVM 分区、OpenSSH 安装
-- **相关**：[[linux的LVM管理]] | [[linux磁盘相关的知识]]
+- **相关**：[[linux/linux的LVM管理|linux的LVM管理]] | [[linux/linux磁盘相关的知识|linux磁盘相关的知识]]
 
 #### 1.2 Ubuntu Server SSH 配置指南
 - **适用场景**：远程服务器管理
 - **关键点**：密钥认证、禁用 root 登录
-- **相关**：[[Ubuntu Server 安装教程]]
+- **相关**：[[linux/linux系统安装教程/Ubuntu Server 安装教程|Ubuntu Server 安装教程]]
 
 #### 1.3 Linux换源
 - **适用场景**：国内网络环境
 - **关键点**：清华/阿里云镜像、DEB822 格式（24.04+）、apt 密钥管理
-- **相关**：[[linux如何修改网络信息]]
+- **相关**：[[linux/linux如何修改网络信息|linux如何修改网络信息]]
 
 #### 1.4 WSL (Windows Subsystem for Linux)
 - **适用场景**：Windows 开发环境
@@ -114,7 +114,7 @@
 #### 1.5 Debian 系统安装教程
 - **适用场景**：Debian 服务器/桌面部署，Ubuntu 用户迁移
 - **关键点**：Stable/Testing/Sid 分支选择、Backports 源、中文配置、SSH 安全加固、GRUB 排错
-- **相关**：[[Ubuntu Server 安装教程]] | [[Linux换源]] | [[Ubuntu Server SSH 配置指南]]
+- **相关**：[[linux/linux系统安装教程/Ubuntu Server 安装教程|Ubuntu Server 安装教程]] | [[linux/Linux换源|Linux换源]] | [[linux/Ubuntu Server SSH 配置指南|Ubuntu Server SSH 配置指南]]
 
 ---
 
@@ -134,19 +134,19 @@
 #### 2.1 Linux 磁盘相关知识
 - **核心概念**：分区表（MBR/GPT）、文件系统（ext4/xfs）、挂载
 - **常用命令**：`lsblk`、`fdisk`、`mkfs`、`mount`
-- **相关**：[[linux的LVM管理]] | [[linux的文件权限]]
+- **相关**：[[linux/linux的LVM管理|linux的LVM管理]] | [[linux/linux的文件权限|linux的文件权限]]
 
 #### 2.2 Linux LVM 管理
 - **核心概念**：PV → VG → LV 三层架构
 - **常用场景**：动态扩容、快照备份
-- **相关**：[[linux磁盘相关的知识]] | [[cpu的线程和内核]]
+- **相关**：[[linux/linux磁盘相关的知识|linux磁盘相关的知识]] | [[linux/cpu的线程和内核|cpu的线程和内核]]
 
 #### 2.3 SMB/CIFS 共享文件夹挂载（5 册系列）
 - **核心概念**：SMB 方言是**协商结果**而非固定版本（`vers=default`）、CIFS 挂载点的 `uid`/`gid`/`file_mode` 语义、凭据文件、`/etc/fstab` 与 systemd 的开机顺序
 - **常用命令**：`mount -t cifs`、`smbclient -L`、`findmnt`、`dmesg | grep -i cifs`、`mount -vvv`
-- **分册**：[[SMB挂载-01-协议选型]] → [[SMB挂载-02-手动挂载]] → [[SMB挂载-03-凭据与开机自动挂载]] → [[SMB挂载-04-排错]] → [[SMB挂载-05-容器内挂载]]
+- **分册**：[[linux/SMB挂载/SMB挂载-01-协议选型|SMB挂载-01-协议选型]] → [[linux/SMB挂载/SMB挂载-02-手动挂载|SMB挂载-02-手动挂载]] → [[linux/SMB挂载/SMB挂载-03-凭据与开机自动挂载|SMB挂载-03-凭据与开机自动挂载]] → [[linux/SMB挂载/SMB挂载-04-排错|SMB挂载-04-排错]] → [[linux/SMB挂载/SMB挂载-05-容器内挂载|SMB挂载-05-容器内挂载]]
 - **最该记住的一句**：`mount error(13)` 不是结论、只是入口——先去内核日志找同现的 `NT_STATUS_LOGON_FAILURE` 判断方向，别看到 13 就去 ping
-- **相关**：[[linux磁盘相关的知识]] | [[linux的文件权限]] | [[Linux的文件系统结构]] | [[网络协议详解-WebDAV_Samba_FTP_iSCSI]]
+- **相关**：[[linux/linux磁盘相关的知识|linux磁盘相关的知识]] | [[linux/linux的文件权限|linux的文件权限]] | [[linux/Linux的文件系统结构|Linux的文件系统结构]] | [[网络协议详解-WebDAV_Samba_FTP_iSCSI|网络协议详解-WebDAV_Samba_FTP_iSCSI]]
 
 ---
 
@@ -155,17 +155,17 @@
 #### 3.1 CPU 核心与线程
 - **核心概念**：物理核心 vs 逻辑线程、超线程技术
 - **常用命令**：`lscpu`、`top`、`htop`
-- **相关**：[[linux磁盘相关的知识]] | [[linux的LVM管理]]
+- **相关**：[[linux/linux磁盘相关的知识|linux磁盘相关的知识]] | [[linux/linux的LVM管理|linux的LVM管理]]
 
 #### 3.2 Linux 文件系统结构
 - **核心概念**：FHS 标准、根目录层级、`/etc`/`/var`/`/usr`/`/proc` 等目录用途
 - **常用命令**：`lsblk`、`df`、`du`、`mount`
-- **相关**：[[linux磁盘相关的知识]] | [[linux的文件权限]] | [[linux常用命令/Linux 文件与目录操作]]
+- **相关**：[[linux/linux磁盘相关的知识|linux磁盘相关的知识]] | [[linux/linux的文件权限|linux的文件权限]] | [[linux/linux常用命令/Linux 文件与目录操作|Linux 文件与目录操作]]
 
 #### 3.3 Linux 文件权限
 - **核心概念**：rwx 权限、chmod/chown、用户组管理
 - **常用命令**：`chmod`、`chown`、`usermod`
-- **相关**：[[linux磁盘相关的知识]] | [[linux的LVM管理]]
+- **相关**：[[linux/linux磁盘相关的知识|linux磁盘相关的知识]] | [[linux/linux的LVM管理|linux的LVM管理]]
 
 ---
 
@@ -191,38 +191,38 @@
 #### 4.1 Linux 网络配置
 - **核心概念**：Netplan YAML 配置、静态 IP/DHCP
 - **常用命令**：`ip a`、`netplan apply`、`nmcli`
-- **相关**：[[Linux换源]] | [[Ubuntu curl SSL连接问题排查]]
+- **相关**：[[linux/Linux换源|Linux换源]] | [[linux/Ubuntu curl SSL连接问题排查|Ubuntu curl SSL连接问题排查]]
 
 #### 4.2 Ubuntu curl SSL 连接问题排查
 - **核心问题**：旁路由 ICMP 重定向导致 SSL 握手失败
 - **解决方案**：MASQUERADE、禁用 ICMP 重定向
-- **相关**：[[linux如何修改网络信息]]
+- **相关**：[[linux/linux如何修改网络信息|linux如何修改网络信息]]
 
 #### 4.3 Linux 网络信息查询与概念
 - **核心概念**：IP 地址与子网、路由表、DNS 解析、ARP 邻居发现、TCP/UDP Socket
 - **查询命令**：`ip`（link/addr/route/neigh）、`ss`、`dig`、`resolvectl`、`iw`、`tcpdump`
 - **入口**：[[linux/Linux网络信息获取与概念/_index|Linux 网络信息获取与概念 索引]]
 - **相关笔记**：
-  - [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息]] - `ip link`、`ethtool`、MAC/MTU
-  - [[linux/Linux网络信息获取与概念/03_IP地址与子网信息]] - `ip addr`、CIDR、子网掩码
-  - [[linux/Linux网络信息获取与概念/04_路由表信息]] - `ip route`、路由决策、策略路由
-  - [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息]] - `dig`、`resolvectl`、DNS 配置体系
-  - [[linux/Linux网络信息获取与概念/06_ARP与邻居发现]] - `ip neigh`、ARP 状态机
-  - [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息]] - `ss`、TCP 状态、Recv-Q/Send-Q
-  - [[linux/Linux网络信息获取与概念/10_抓包与协议分析基础]] - `tcpdump`、BPF 过滤
+  - [[linux/Linux网络信息获取与概念/02_网络接口与链路层信息|02_网络接口与链路层信息]] - `ip link`、`ethtool`、MAC/MTU
+  - [[linux/Linux网络信息获取与概念/03_IP地址与子网信息|03_IP地址与子网信息]] - `ip addr`、CIDR、子网掩码
+  - [[linux/Linux网络信息获取与概念/04_路由表信息|04_路由表信息]] - `ip route`、路由决策、策略路由
+  - [[linux/Linux网络信息获取与概念/05_DNS解析与域名信息|05_DNS解析与域名信息]] - `dig`、`resolvectl`、DNS 配置体系
+  - [[linux/Linux网络信息获取与概念/06_ARP与邻居发现|06_ARP与邻居发现]] - `ip neigh`、ARP 状态机
+  - [[linux/Linux网络信息获取与概念/07_Socket连接与传输层信息|07_Socket连接与传输层信息]] - `ss`、TCP 状态、Recv-Q/Send-Q
+  - [[linux/Linux网络信息获取与概念/10_抓包与协议分析基础|10_抓包与协议分析基础]] - `tcpdump`、BPF 过滤
 - **与 4.1 的区别**：本笔记只讲**查询/获取**和**概念理解**，4.1 侧重**修改配置**
 
 #### 4.4 GitHub 国内网络连接超时解决方案
 - **核心问题**：agent / 工具从大陆网络拉取 GitHub 包超时
 - **解决方案**：诊断定位卡点 → 走代理 / 国内镜像 / hosts·gh-proxy 工具
 - **入口**：[[linux/GitHub 国内网络连接超时解决方案/README|GitHub 国内网络连接超时解决方案]]（7 章拆分版）
-- **相关**：[[Ubuntu curl SSL连接问题排查]] | [[Linux换源]]
+- **相关**：[[linux/Ubuntu curl SSL连接问题排查|Ubuntu curl SSL连接问题排查]] | [[linux/Linux换源|Linux换源]]
 
 #### 4.5 Ubuntu 服务器配置代理与 Docker 出网
 - **核心问题**：Ubuntu Server 上命令行 / apt / git / Docker 整条出网链路被墙
 - **解决方案**：mihomo 内核 + systemd → config.yaml（订阅/分组/规则）→ 系统环境变量 / apt / git → Docker daemon 与容器显式代理
 - **入口**：[[linux/Ubuntu服务器配置代理与Docker出网/README|Ubuntu 服务器配置代理与 Docker 出网]]（6 章拆分版）
-- **相关**：[[docker/docker进行代理]] | [[linux/GitHub 国内网络连接超时解决方案/README|GitHub 国内网络连接超时解决方案]]
+- **相关**：[[docker/docker进行代理|docker进行代理]] | [[linux/GitHub 国内网络连接超时解决方案/README|GitHub 国内网络连接超时解决方案]]
 
 ---
 
@@ -235,77 +235,77 @@
 #### 5.2 Linux 文件与目录操作
 - **适用场景**：日常文件管理、批量操作
 - **命令**：`ls`、`cp`、`mv`、`rm`、`find`、`tar`
-- **相关**：[[linux常用命令/Linux 文件内容查看与搜索]]
+- **相关**：[[linux/linux常用命令/Linux 文件内容查看与搜索|Linux 文件内容查看与搜索]]
 
 #### 5.3 Linux 文件内容查看与搜索
 - **适用场景**：日志查看、内容搜索
 - **命令**：`cat`、`less`、`head`、`tail`、`grep`
-- **相关**：[[linux常用命令/Linux 文本处理三剑客]]
+- **相关**：[[linux/linux常用命令/Linux 文本处理三剑客|Linux 文本处理三剑客]]
 
 #### 5.4 Linux 文本处理三剑客
 - **适用场景**：日志分析、数据处理、批量替换
 - **命令**：`sed`、`awk`、`cut`、`sort`、`uniq`
-- **相关**：[[linux常用命令/Linux Shell 实用技巧]]
+- **相关**：[[linux/linux常用命令/Linux Shell 实用技巧|Linux Shell 实用技巧]]
 
 #### 5.5 Linux 进程管理与系统监控
 - **适用场景**：服务管理、性能监控、故障排查
 - **命令**：`ps`、`top`、`systemctl`、`journalctl`
-- **相关**：[[linux常用命令/Linux 网络诊断与排障]]
+- **相关**：[[linux/linux常用命令/Linux 网络诊断与排障|Linux 网络诊断与排障]]
 
 #### 5.6 Linux 网络诊断与排障
 - **适用场景**：网络连通性排查、HTTP 测试、抓包分析
 - **命令**：`ping`、`curl`、`ss`、`tcpdump`、`dig`
-- **相关**：[[linux如何修改网络信息]]
+- **相关**：[[linux/linux如何修改网络信息|linux如何修改网络信息]]
 
 #### 5.7 Linux 权限管理基础
 - **适用场景**：文件权限设置、多用户协作、安全加固
 - **命令**：`chmod`、`chown`、`umask`
-- **相关**：[[linux的文件权限]] | [[linux常用命令/Linux 用户管理]]
+- **相关**：[[linux/linux的文件权限|linux的文件权限]] | [[linux/linux常用命令/Linux 用户管理|Linux 用户管理]]
 
 #### 5.8 Linux 用户管理
 - **适用场景**：用户账户管理、密码策略、sudo 提权、用户组管理
 - **命令**：`useradd`、`passwd`、`sudo`、`su`、`groupadd`
-- **相关**：[[linux常用命令/Linux 权限管理基础]]
+- **相关**：[[linux/linux常用命令/Linux 权限管理基础|Linux 权限管理基础]]
 
 #### 5.9 Linux 定时任务与自动化
 - **适用场景**：周期性任务调度、系统自动化运维
 - **命令**：`crontab`、`at`、`systemctl`、`journalctl`
-- **相关**：[[linux常用命令/Linux 进程管理与系统监控]]
+- **相关**：[[linux/linux常用命令/Linux 进程管理与系统监控|Linux 进程管理与系统监控]]
 
 #### 5.10 Linux 远程连接与文件传输
 - **适用场景**：远程服务器管理、文件同步与备份、端口转发
 - **命令**：`ssh`、`scp`、`rsync`、`sftp`
-- **相关**：[[Ubuntu Server SSH 配置指南]]
+- **相关**：[[linux/Ubuntu Server SSH 配置指南|Ubuntu Server SSH 配置指南]]
 
 #### 5.11 Linux 系统信息与硬件管理
 - **适用场景**：系统排障、资源配置、硬件信息查询
 - **命令**：`uname`、`lscpu`、`free`、`dmidecode`、`dmesg`
-- **相关**：[[linux常用命令/Linux 进程管理与系统监控]]
+- **相关**：[[linux/linux常用命令/Linux 进程管理与系统监控|Linux 进程管理与系统监控]]
 
 #### 5.12 Linux 日志管理
 - **适用场景**：日志查看、集中收集、轮转清理、故障排查
 - **命令**：`journalctl`、`rsyslog`、`logrotate`
-- **相关**：[[linux常用命令/Linux 进程管理与系统监控]]
+- **相关**：[[linux/linux常用命令/Linux 进程管理与系统监控|Linux 进程管理与系统监控]]
 
 #### 5.13 Linux 磁盘与存储管理
 - **适用场景**：磁盘空间告警、分区管理、挂载配置
 - **命令**：`df`、`du`、`fdisk`、`mount`
-- **相关**：[[linux磁盘相关的知识]]
+- **相关**：[[linux/linux磁盘相关的知识|linux磁盘相关的知识]]
 
 #### 5.14 Linux 软件包管理
 - **适用场景**：软件安装、系统更新
 - **命令**：`apt`、`dnf`、`pacman`
-- **相关**：[[Linux换源]]
+- **相关**：[[linux/Linux换源|Linux换源]]
 
 #### 5.15 Linux Shell 实用技巧
 - **适用场景**：提升命令行效率、脚本编写
 - **命令**：管道、重定向、别名、快捷键
-- **相关**：[[linux常用命令/Linux 文本处理三剑客]]
+- **相关**：[[linux/linux常用命令/Linux 文本处理三剑客|Linux 文本处理三剑客]]
 
 #### 5.16 用命令文件下载（Linux/macOS）
 - **适用场景**：命令行下载文件、断点续传、并发重试、批量下载脚本
 - **命令**：`curl`、`wget`、`aria2c`、`sha256sum`
-- **相关**：[[linux常用命令/Linux 网络诊断与排障]] | [[linux/Linux换源]] | [[Shell脚本入门教程]]
+- **相关**：[[linux/linux常用命令/Linux 网络诊断与排障|Linux 网络诊断与排障]] | [[linux/Linux换源|Linux换源]] | [[Shell脚本入门教程|Shell脚本入门教程]]
 
 ---
 
@@ -374,20 +374,20 @@
 ## 📝 学习路径建议
 
 ### 路径一：服务器管理员
-1. [[Ubuntu Server 安装教程]] → [[Ubuntu Server SSH 配置指南]] → [[Linux换源]]
-2. [[linux系统安装教程/Debian安装教程]] → [[linux常用命令/Linux 软件包管理]]
-3. [[linux常用命令/Linux 文件与目录操作]] → [[linux常用命令/Linux 磁盘与存储管理]] → [[linux磁盘相关的知识]]
-3. [[linux常用命令/Linux 网络诊断与排障]] → [[linux如何修改网络信息]] → [[linux的文件权限]]
+1. [[linux/linux系统安装教程/Ubuntu Server 安装教程|Ubuntu Server 安装教程]] → [[linux/Ubuntu Server SSH 配置指南|Ubuntu Server SSH 配置指南]] → [[linux/Linux换源|Linux换源]]
+2. [[linux/linux系统安装教程/Debian安装教程|Debian安装教程]] → [[linux/linux常用命令/Linux 软件包管理|Linux 软件包管理]]
+3. [[linux/linux常用命令/Linux 文件与目录操作|Linux 文件与目录操作]] → [[linux/linux常用命令/Linux 磁盘与存储管理|Linux 磁盘与存储管理]] → [[linux/linux磁盘相关的知识|linux磁盘相关的知识]]
+3. [[linux/linux常用命令/Linux 网络诊断与排障|Linux 网络诊断与排障]] → [[linux/linux如何修改网络信息|linux如何修改网络信息]] → [[linux/linux的文件权限|linux的文件权限]]
 
 ### 路径二：开发环境搭建
-1. [[WSL-Windows子系统forLinux]] → [[Linux换源]]
-2. [[linux常用命令/Linux Shell 实用技巧]] → [[linux常用命令/Linux 文本处理三剑客]]
-3. [[linux常用命令/Linux 权限管理基础]] → [[linux常用命令/Linux 软件包管理]]
+1. [[linux/WSL-Windows子系统forLinux|WSL-Windows子系统forLinux]] → [[linux/Linux换源|Linux换源]]
+2. [[linux/linux常用命令/Linux Shell 实用技巧|Linux Shell 实用技巧]] → [[linux/linux常用命令/Linux 文本处理三剑客|Linux 文本处理三剑客]]
+3. [[linux/linux常用命令/Linux 权限管理基础|Linux 权限管理基础]] → [[linux/linux常用命令/Linux 软件包管理|Linux 软件包管理]]
 
 ### 路径三：命令与排障进阶
-1. [[Linux 常用命令速查索引]]（入口导航）
-2. [[linux常用命令/Linux 文本处理三剑客]] → [[linux常用命令/Linux 网络诊断与排障]]
-3. [[Ubuntu curl SSL连接问题排查]] → [[linux如何修改网络信息]]
+1. [[linux/linux常用命令/Linux 常用命令速查索引|Linux 常用命令速查索引]]（入口导航）
+2. [[linux/linux常用命令/Linux 文本处理三剑客|Linux 文本处理三剑客]] → [[linux/linux常用命令/Linux 网络诊断与排障|Linux 网络诊断与排障]]
+3. [[linux/Ubuntu curl SSL连接问题排查|Ubuntu curl SSL连接问题排查]] → [[linux/linux如何修改网络信息|linux如何修改网络信息]]
 
 ---
 
@@ -395,28 +395,38 @@
 
 | 文件 | 更新日期 |
 |------|----------|
-| [[SMB挂载-00-总目录]] | 2026-09-18 |
-| [[用命令文件下载（Linux-macOS）]] | 2026-08-31 |
+| [[linux/linux磁盘相关的知识\|Linux 磁盘管理]] | 2026-12-11 |
+| [[linux/SMB挂载/SMB挂载-00-总目录\|SMB/CIFS 挂载到 Linux · 总目录]] | 2026-09-18 |
+| [[linux/linux的文件权限\|Linux 文件权限管理]] | 2026-09-14 |
+| [[linux/linux常用命令/Linux 权限管理基础\|Linux 权限管理基础]] | 2026-09-14 |
+| [[linux/用命令文件下载（Linux-macOS）\|用命令文件下载（Linux/macOS）]] | 2026-08-31 |
 | [[linux/Ubuntu服务器配置代理与Docker出网/README\|Ubuntu 服务器配置代理与 Docker 出网]] | 2026-08-29 |
 | [[linux/GitHub 国内网络连接超时解决方案/README\|GitHub 国内网络连接超时解决方案]] | 2026-08-29 |
-| [[linux系统安装教程/Debian安装教程]] | 2026-07-29 |
-| [[Linux 常用命令速查索引]] | 2026-07-29 |
-| [[linux常用命令/Linux 定时任务与自动化]] | 2026-07-29 |
-| [[linux常用命令/Linux 远程连接与文件传输]] | 2026-07-29 |
-| [[linux常用命令/Linux 系统信息与硬件管理]] | 2026-07-29 |
-| [[linux常用命令/Linux 日志管理]] | 2026-07-29 |
-| [[linux常用命令/Linux 用户管理]] | 2026-07-29 |
-| [[linux常用命令/Linux 文件与目录操作]] | 2026-07-29 |
-| [[linux常用命令/Linux 文本处理三剑客]] | 2026-07-29 |
-| [[linux常用命令/Linux 网络诊断与排障]] | 2026-07-29 |
-| [[Linux换源]] | 2026-07-28 |
-| [[Ubuntu curl SSL连接问题排查]] | 2026-03-29 |
-| [[WSL-Windows子系统forLinux]] | 2026-03-29 |
-| [[linux如何修改网络信息]] | 2026-07-29 |
-| [[linux/Linux网络信息获取与概念/_index|Linux 网络信息获取与概念]] | 2026-07-29 |
+| [[linux/linux系统安装教程/Debian安装教程\|Debian 系统安装教程]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 远程连接与文件传输\|Linux 远程连接与文件传输]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 进程管理与系统监控\|Linux 进程管理与系统监控]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 软件包管理\|Linux 软件包管理]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 网络诊断与排障\|Linux 网络诊断与排障]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 系统信息与硬件管理\|Linux 系统信息与硬件管理]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 磁盘与存储管理\|Linux 磁盘与存储管理]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 用户管理\|Linux 用户管理]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 日志管理\|Linux 日志管理]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 文本处理三剑客\|Linux 文本处理三剑客]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 文件内容查看与搜索\|Linux 文件内容查看与搜索]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 文件与目录操作\|Linux 文件与目录操作]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 常用命令速查索引\|Linux 常用命令速查索引]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux 定时任务与自动化\|Linux 定时任务与自动化]] | 2026-07-29 |
+| [[linux/linux常用命令/Linux Shell 实用技巧\|Linux Shell 实用技巧]] | 2026-07-29 |
+| [[linux/linux如何修改网络信息\|Linux 网络配置]] | 2026-07-29 |
+| [[linux/Linux网络信息获取与概念/_index\|Linux 网络信息获取与概念 - 导航索引]] | 2026-07-29 |
+| [[linux/Linux的文件系统结构\|Linux 文件系统结构]] | 2026-07-29 |
+| [[linux/linux系统安装教程/Ubuntu Server 安装教程\|Ubuntu Server 安装教程]] | 2026-07-28 |
+| [[linux/linux的LVM管理\|LVM 逻辑卷管理]] | 2026-07-28 |
+| [[linux/cpu的线程和内核\|CPU 核心与线程]] | 2026-07-28 |
+| [[linux/Linux换源\|Linux 软件源配置]] | 2026-07-28 |
 
 ---
 
 ## 相关文档
 
-- [[../00-索引/MOC|主索引]]
+- [[知识库总索引 MOC|主索引]]
```

## linux/linux常用命令/Linux Shell 实用技巧.md

```diff
--- original/linux/linux常用命令/Linux Shell 实用技巧.md
+++ updated/linux/linux常用命令/Linux Shell 实用技巧.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 软件包管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]]
 
 > [!note]
 > 本章是全书"从会用到用好"的进阶篇章。你将系统学习 Shell 的高效使用技巧：管道与重定向的灵活组合、环境变量配置、别名与命令历史、终端快捷键，以及大量实用的一行命令案例。掌握这些技巧后，你的命令行效率将提升一个台阶。
@@ -782,3 +784,5 @@
 ## 下一步
 
 至此，《Linux 常用命令实战手册》的所有章节已全部完成。你可以回到目录页，将全书作为日常参考手册使用。遇到具体问题时，前三章（文件操作、文本查看、三剑客）是最常用的部分，第五到七章可在排查问题时按需查阅。命令行是一把越用越锋利的工具，祝你在日常使用中不断精进！
+
+> [[linux/linux常用命令/Linux 软件包管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]]
```

## linux/linux常用命令/Linux 定时任务与自动化.md

```diff
--- original/linux/linux常用命令/Linux 定时任务与自动化.md
+++ updated/linux/linux常用命令/Linux 定时任务与自动化.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 进程管理与系统监控|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 系统信息与硬件管理|下一篇 →]]
 
 > [!note]
 > 定时任务是 Linux 运维的核心技能之一。从传统的 cron 到现代的 systemd-timer，从一次性任务到周期性调度，本章覆盖 Linux 下所有主流定时任务方案，帮你实现系统自动化运维。
@@ -502,3 +504,5 @@
 > | 非 7x24 任务 | 配置 `/etc/anacrontab` |
 > | 防止重复执行 | `flock -n /tmp/lock.lock cmd` |
 > | 查看 cron 日志 | `sudo tail -f /var/log/syslog \| grep CRON` |
+
+> [[linux/linux常用命令/Linux 进程管理与系统监控|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 系统信息与硬件管理|下一篇 →]]
```

## linux/linux常用命令/Linux 常用命令速查索引.md

```diff
--- original/linux/linux常用命令/Linux 常用命令速查索引.md
+++ updated/linux/linux常用命令/Linux 常用命令速查索引.md
@@ -15,39 +15,40 @@
 
 ## 基础操作
 
-- [[linux常用命令/Linux 文件与目录操作]] — ls、cp、mv、rm、find、tar、通配符
-- [[linux常用命令/Linux 文件内容查看与搜索]] — cat、less、head、tail、grep
+- [[linux/linux常用命令/Linux 文件与目录操作|Linux 文件与目录操作]] — ls、cp、mv、rm、find、tar、通配符
+- [[linux/linux常用命令/Linux 文件内容查看与搜索|Linux 文件内容查看与搜索]] — cat、less、head、tail、grep
 
 ## 文本处理
 
-- [[linux常用命令/Linux 文本处理三剑客]] — sed、awk、cut、sort、uniq + 管道组合
+- [[linux/linux常用命令/Linux 文本处理三剑客|Linux 文本处理三剑客]] — sed、awk、cut、sort、uniq + 管道组合
 
 ## 系统管理
 
-- [[linux常用命令/Linux 进程管理与系统监控]] — ps、top、systemctl、journalctl、nohup
-- [[linux常用命令/Linux 定时任务与自动化]] — crontab、systemd-timer、at、anacron
-- [[linux常用命令/Linux 系统信息与硬件管理]] — uname、lscpu、free、dmidecode、dmesg
-- [[linux常用命令/Linux 日志管理]] — journalctl、rsyslog、logrotate
-- [[linux常用命令/Linux 磁盘与存储管理]] — df、du、fdisk、mount、lsblk
+- [[linux/linux常用命令/Linux 进程管理与系统监控|Linux 进程管理与系统监控]] — ps、top、systemctl、journalctl、nohup
+- [[linux/linux常用命令/Linux 定时任务与自动化|Linux 定时任务与自动化]] — crontab、systemd-timer、at、anacron
+- [[linux/linux常用命令/Linux 系统信息与硬件管理|Linux 系统信息与硬件管理]] — uname、lscpu、free、dmidecode、dmesg
+- [[linux/linux常用命令/Linux 日志管理|Linux 日志管理]] — journalctl、rsyslog、logrotate
+- [[linux/linux常用命令/Linux 磁盘与存储管理|Linux 磁盘与存储管理]] — df、du、fdisk、mount、lsblk
 
 ## 网络
 
-- [[linux常用命令/Linux 网络诊断与排障]] — ping、curl、ss、tcpdump、dig
+- [[linux/linux常用命令/Linux 网络诊断与排障|Linux 网络诊断与排障]] — ping、curl、ss、tcpdump、dig
 
 ## 远程管理
 
-- [[linux常用命令/Linux 远程连接与文件传输]] — SSH、scp、rsync、sftp、端口转发
+- [[linux/linux常用命令/Linux 远程连接与文件传输|Linux 远程连接与文件传输]] — SSH、scp、rsync、sftp、端口转发
 
 ## 安全与维护
 
-- [[linux常用命令/Linux 权限管理基础]] — chmod、chown、umask、SUID/SGID/Sticky
-- [[linux常用命令/Linux 用户管理]] — useradd、passwd、sudo、用户组管理
-- [[linux常用命令/Linux 软件包管理]] — apt、dnf、pacman
+- [[linux/linux常用命令/Linux 权限管理基础|Linux 权限管理基础]] — chmod、chown、umask、SUID/SGID/Sticky
+- [[linux/linux常用命令/Linux 用户管理|Linux 用户管理]] — useradd、passwd、sudo、用户组管理
+- [[linux/linux常用命令/Linux 软件包管理|Linux 软件包管理]] — apt、dnf、pacman
 
 ## 进阶
 
-- [[linux常用命令/Linux Shell 实用技巧]] — 管道、重定向、别名、环境变量、一行命令
+- [[linux/linux常用命令/Linux Shell 实用技巧|Linux Shell 实用技巧]] — 管道、重定向、别名、环境变量、一行命令
+- [[linux/用命令文件下载（Linux-macOS）|用命令文件下载（Linux/macOS）]] — curl、wget、aria2 命令行下载实战（独立笔记）
 
 ---
 
-> 建议学习顺序：文件 → 搜索 → 三剑客 → 进程 → 网络 → 权限 → 磁盘 → 包管理 → Shell
+> 建议学习顺序：文件 → 搜索 → 三剑客 → 进程（含定时任务、系统信息、日志）→ 网络（含远程连接）→ 权限（含用户）→ 磁盘 → 包管理 → Shell
```

## linux/linux常用命令/Linux 文件与目录操作.md

```diff
--- original/linux/linux常用命令/Linux 文件与目录操作.md
+++ updated/linux/linux常用命令/Linux 文件与目录操作.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 文件内容查看与搜索|下一篇 →]]
 
 > [!note]
 > 本章是 Linux 命令实战的起点。你将掌握文件与目录操作中最核心的命令：如何查看、复制、移动、删除、创建文件与目录，以及如何用通配符批量操作和查找文件。这些命令在日常开发和运维中几乎每天都在使用，熟练掌握它们是高效使用 Linux 的第一步。
@@ -394,3 +396,5 @@
 ## 下一步
 
 在掌握了文件和目录的基本操作后，第二章将深入 **文件内容查看与搜索**，学习如何用 `cat`、`less`、`head`、`tail` 查看文件内容，以及用 `grep` 搜索文本内容——这些是日志分析和日常排查的必备技能。
+
+> [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 文件内容查看与搜索|下一篇 →]]
```

## linux/linux常用命令/Linux 文件内容查看与搜索.md

```diff
--- original/linux/linux常用命令/Linux 文件内容查看与搜索.md
+++ updated/linux/linux常用命令/Linux 文件内容查看与搜索.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 文件与目录操作|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 文本处理三剑客|下一篇 →]]
 
 > [!note]
 > 上一章我们学会了如何操作文件和目录本身——列出、复制、移动、删除、查找。但这些操作大多停留在"文件外壳"层面。本章我们正式进入文件内部，学习如何查看文件内容、快速搜索需要的信息、实时跟踪日志变化，以及对比文件差异。这些是诊断问题和理解系统状态的必备技能。
@@ -161,7 +163,7 @@
 | `-c` | 计数匹配行 | `grep -c "404" access.log` |
 | `-v` | 反向匹配（排除） | `grep -v "^#" nginx.conf` |
 | `-r` / `-R` | 递归搜索目录 | `grep -r "api_key" ./config/` |
-| `-E` | 扩展正则 | `grep -E "err|fail|warn" log` |
+| `-E` | 扩展正则 | `grep -E "err\|fail\|warn" log` |
 | `-l` | 只显示文件名 | `grep -l "TODO" *.py` |
 | `-w` | 匹配整个单词 | `grep -w "is" file` |
 | `--color` | 高亮匹配内容 | `grep --color "error" log` |
@@ -405,3 +407,5 @@
 ---
 
 **下一章预告**：如果说 `grep` 只是文本处理的"哨兵"，那么 `sed` 和 `awk` 就是真正的"特种部队"。下一章我们将深入文本处理三剑客，学习如何用 `sed` 做流式编辑、用 `awk` 做结构化数据分析，以及如何组合它们完成日志统计、数据提取等实际任务。
+
+> [[linux/linux常用命令/Linux 文件与目录操作|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 文本处理三剑客|下一篇 →]]
```

## linux/linux常用命令/Linux 文本处理三剑客.md

```diff
--- original/linux/linux常用命令/Linux 文本处理三剑客.md
+++ updated/linux/linux常用命令/Linux 文本处理三剑客.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 文件内容查看与搜索|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 进程管理与系统监控|下一篇 →]]
 
 > [!note]
 > 本章是全书篇幅最长、实战性最强的一章。你将系统学习 Linux 文本处理的四大核心工具：sed（流编辑）、awk（结构化分析）、cut（列提取）、sort 与 uniq（排序去重），并通过管道组合它们来解决真实的日志分析和数据处理问题。学完本章后，你将能用一行命令完成许多在其他语言中需要几十行代码才能做到的事情。
@@ -786,3 +788,5 @@
 ## 下一步
 
 文本处理三剑客让你拥有了"命令行数据分析"的核心能力。第四章将转向**进程管理与系统监控**，学习如何使用 `ps`、`top`、`systemctl` 来管理和排查系统进程，以及后台作业的灵活控制。
+
+> [[linux/linux常用命令/Linux 文件内容查看与搜索|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 进程管理与系统监控|下一篇 →]]
```

## linux/linux常用命令/Linux 日志管理.md

```diff
--- original/linux/linux常用命令/Linux 日志管理.md
+++ updated/linux/linux常用命令/Linux 日志管理.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 系统信息与硬件管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 网络诊断与排障|下一篇 →]]
 
 > [!note]
 > 日志是系统排障的"黑匣子"。从 journald 的二进制日志到 rsyslog 的灵活路由，从 logrotate 的自动轮转到集中式日志收集，本章帮你建立完整的日志管理知识体系，让排查问题时不再大海捞针。
@@ -504,3 +506,5 @@
 > | 清理 journald | `sudo journalctl --vacuum-size=500M` |
 > | 手动轮转日志 | `sudo logrotate -f /etc/logrotate.d/nginx` |
 > | 调试轮转 | `sudo logrotate -d /etc/logrotate.conf` |
+
+> [[linux/linux常用命令/Linux 系统信息与硬件管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 网络诊断与排障|下一篇 →]]
```

## linux/linux常用命令/Linux 权限管理基础.md

```diff
--- original/linux/linux常用命令/Linux 权限管理基础.md
+++ updated/linux/linux常用命令/Linux 权限管理基础.md
@@ -6,6 +6,8 @@
 status: updated
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 远程连接与文件传输|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 用户管理|下一篇 →]]
 
 > [!note]
 > 本章将带你系统理解 Linux 的权限模型。从文件的 rwx 权限位到 chmod 的数字/符号模式，从所有者管理到 SUID/SGID/Sticky Bit 特殊权限，再到 umask 默认权限控制。学完本章，你将能精准控制谁可以读、写、执行你的文件——这是 Linux 安全的第一道防线，也是日常运维中最容易出问题的地方。
@@ -115,7 +117,7 @@
 ```
 
 > [!note] 补充：有效 GID 可以被临时改变
-> 进程的有效 GID 与用户的主组配置并不总是相等。用 `newgrp <组名>` 或 `sg <组名> -c '命令'` 可以临时切换当前 shell / 进程的有效 GID，此后新建文件的组会跟随切换后的值。但这只影响当前会话，不会改动 `/etc/passwd` 里的主组配置——用户与组的完整管理见 [[linux常用命令/Linux 用户管理|Linux 用户管理]]。
+> 进程的有效 GID 与用户的主组配置并不总是相等。用 `newgrp <组名>` 或 `sg <组名> -c '命令'` 可以临时切换当前 shell / 进程的有效 GID，此后新建文件的组会跟随切换后的值。但这只影响当前会话，不会改动 `/etc/passwd` 里的主组配置——用户与组的完整管理见 [[linux/linux常用命令/Linux 用户管理|Linux 用户管理]]。
 
 SGID 对目录的完整用法（含数字模式 `2755`）见下文 **6.4 特殊权限：SUID / SGID / Sticky Bit**。
 
@@ -620,3 +622,5 @@
 | 日期 | 变更 |
 |------|------|
 | 2026-09-14 | 新增 6.1 两节：**「新建文件的默认所有者与所属组」**（Owner 归创建者、Group 默认取进程有效主组而非任意附加组、父目录 SGID 例外、`newgrp`/`sg` 临时切换有效 GID）与**「权限判定的匹配顺序：首项匹配（First-Match Wins）」**（所有者 → 组 → 其他人三步命中即停、不叠加不取交集；组只读不影响所有者写入的实例；`----rw-r--` 反直觉陷阱；root 绕过权限位但执行仍需任一 `x` 位）。两节均补 `[!tip] 大白话` 类比；本章总结同步补充对应要点 |
+
+> [[linux/linux常用命令/Linux 远程连接与文件传输|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 用户管理|下一篇 →]]
```

## linux/linux常用命令/Linux 用户管理.md

```diff
--- original/linux/linux常用命令/Linux 用户管理.md
+++ updated/linux/linux常用命令/Linux 用户管理.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 权限管理基础|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 磁盘与存储管理|下一篇 →]]
 
 > [!note]
 > Linux 是多用户操作系统，用户管理是系统安全的基石。从创建用户到配置 sudo 提权，从密码策略到用户组权限隔离，本章覆盖日常运维中所有用户管理操作，帮你理解 Linux 的用户体系并安全地管理系统账户。
@@ -633,4 +635,6 @@
 > | 查看组信息 | `groups bob` |
 
 > [!tip]
-> **学习路径建议：** 结合 [[linux常用命令/Linux 权限管理基础]] 一起学习，用户管理解决"谁可以访问"，权限管理解决"可以做什么"，两者共同构成 Linux 访问控制体系。
+> **学习路径建议：** 结合 [[linux/linux常用命令/Linux 权限管理基础|Linux 权限管理基础]] 一起学习，用户管理解决"谁可以访问"，权限管理解决"可以做什么"，两者共同构成 Linux 访问控制体系。
+
+> [[linux/linux常用命令/Linux 权限管理基础|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 磁盘与存储管理|下一篇 →]]
```

## linux/linux常用命令/Linux 磁盘与存储管理.md

```diff
--- original/linux/linux常用命令/Linux 磁盘与存储管理.md
+++ updated/linux/linux常用命令/Linux 磁盘与存储管理.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 用户管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 软件包管理|下一篇 →]]
 
 > [!note]
 > 磁盘空间告警是运维工作中最常见的"深夜电话"触发源之一。本章将系统性地讲解 Linux 磁盘与存储管理相关的核心命令：如何查看磁盘空间（df）、统计目录大小（du）、识别块设备（lsblk）、创建分区（fdisk）、格式化文件系统（mkfs）以及挂载和卸载（mount/umount）。学完本章，你不仅能独立完成磁盘管理的日常操作，还能按流程高效排查磁盘空间告警。
@@ -805,3 +807,5 @@
 ## 下一步
 
 掌握了磁盘管理的核心操作后，第八章将转向 **软件包管理**，学习如何在 Debian/Ubuntu、Red Hat 系、Arch Linux 等不同发行版中进行软件安装、更新和卸载，以及如何处理常见的依赖问题和换源配置。
+
+> [[linux/linux常用命令/Linux 用户管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 软件包管理|下一篇 →]]
```

## linux/linux常用命令/Linux 系统信息与硬件管理.md

```diff
--- original/linux/linux常用命令/Linux 系统信息与硬件管理.md
+++ updated/linux/linux常用命令/Linux 系统信息与硬件管理.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 定时任务与自动化|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 日志管理|下一篇 →]]
 
 > [!note]
 > 排查问题、配置系统、申请资源时，快速获取系统信息是基本功。从内核版本到 CPU 架构，从内存大小到磁盘硬件信息，本章整理所有常用的系统查询命令，帮你一眼看透机器的软硬件全貌。
@@ -445,3 +447,5 @@
 > | 内核日志 | `dmesg \| tail` |
 > | 内核参数 | `sysctl -a` |
 > | 时间与时区 | `timedatectl` |
+
+> [[linux/linux常用命令/Linux 定时任务与自动化|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 日志管理|下一篇 →]]
```

## linux/linux常用命令/Linux 网络诊断与排障.md

```diff
--- original/linux/linux常用命令/Linux 网络诊断与排障.md
+++ updated/linux/linux常用命令/Linux 网络诊断与排障.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 日志管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 远程连接与文件传输|下一篇 →]]
 
 > [!note]
 > 网络问题是日常开发和运维中最常遇到的故障来源之一。本章将系统性地介绍 Linux 下的网络诊断工具链：从连通性测试、DNS 解析、路由追踪，到端口检测、HTTP 服务验证和抓包分析。学完本章，你将掌握一套完整的网络排障方法，遇到网络问题时不再是盲目猜测，而是逐步排查、精准定位。
@@ -740,3 +742,5 @@
 ## 下一步
 
 掌握了网络诊断工具后，第六章将转向 **权限管理与安全基础**，学习 Linux 文件权限模型、chmod/chown 的实战用法，以及如何设置安全的默认权限。
+
+> [[linux/linux常用命令/Linux 日志管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 远程连接与文件传输|下一篇 →]]
```

## linux/linux常用命令/Linux 软件包管理.md

```diff
--- original/linux/linux常用命令/Linux 软件包管理.md
+++ updated/linux/linux常用命令/Linux 软件包管理.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 磁盘与存储管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux Shell 实用技巧|下一篇 →]]
 
 > [!note]
 > 软件包管理是 Linux 日常使用中最频繁的操作之一。安装软件、更新系统、卸载不需要的程序，都离不开包管理器。不同发行版使用不同的包管理器，但核心操作逻辑是相通的。本章覆盖三大主流包管理器（apt、dnf/yum、pacman）的常用操作，并提供跨发行版对照表和常见问题的解决方案。
@@ -345,3 +347,5 @@
 ### 下一步
 
 包管理是系统运维的基础，下一章我们将跳出单个命令的视角，学习 **Shell 实用技巧与命令组合**，看看如何通过管道、重定向和别名等技巧，把学过的命令串起来解决更复杂的实际问题。
+
+> [[linux/linux常用命令/Linux 磁盘与存储管理|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux Shell 实用技巧|下一篇 →]]
```

## linux/linux常用命令/Linux 进程管理与系统监控.md

```diff
--- original/linux/linux常用命令/Linux 进程管理与系统监控.md
+++ updated/linux/linux常用命令/Linux 进程管理与系统监控.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 文本处理三剑客|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 定时任务与自动化|下一篇 →]]
 
 > [!note]
 > 服务器上某个服务突然响应变慢了，是哪个进程占满了 CPU？深夜运行的脚本退出终端后就中断了怎么办？服务挂了该怎么重启？这些问题都绕不开进程管理。本章将系统性地覆盖 Linux 进程查看、实时监控、进程终止、服务管理、日志查询以及后台作业控制，让你能从容应对日常运维中的"进程类"问题。
@@ -649,3 +651,5 @@
 ## 下一步
 
 进程和服务管理是排查问题的核心技能。下一章我们将转向 **网络诊断与排障**，学习如何用 `ping`、`curl`、`ss`、`tcpdump` 等工具诊断网络连通性问题——这是排查"为什么服务访问不了"这类问题的必备技能。
+
+> [[linux/linux常用命令/Linux 文本处理三剑客|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 定时任务与自动化|下一篇 →]]
```

## linux/linux常用命令/Linux 远程连接与文件传输.md

```diff
--- original/linux/linux常用命令/Linux 远程连接与文件传输.md
+++ updated/linux/linux常用命令/Linux 远程连接与文件传输.md
@@ -6,6 +6,8 @@
 status: completed
 source_project: linux-commands
 ---
+
+> [[linux/linux常用命令/Linux 网络诊断与排障|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 权限管理基础|下一篇 →]]
 
 > [!note]
 > 远程连接和文件传输是 Linux 运维的日常操作。从 SSH 远程登录到安全文件复制，从增量同步到端口转发，本章覆盖你在服务器管理中最常用的远程操作命令，帮你高效安全地管理远端机器。
@@ -414,3 +416,5 @@
 > | 交互式传输 | `sftp user@host` |
 > | 生成密钥 | `ssh-keygen -t ed25519` |
 > | 上传公钥 | `ssh-copy-id user@host` |
+
+> [[linux/linux常用命令/Linux 网络诊断与排障|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[linux/linux常用命令/Linux 权限管理基础|下一篇 →]]
```

## linux/linux的LVM管理.md

```diff
--- original/linux/linux的LVM管理.md
+++ updated/linux/linux的LVM管理.md
@@ -1,4 +1,5 @@
 ---
+title: LVM 逻辑卷管理
 tags: [linux, lvm, storage]
 created: 2025-01-01
 updated: 2026-07-28
@@ -795,8 +796,8 @@
 ```
 
 ## 相关文档
-- [[linux MOC]] - Linux 学习笔记索引
-- [[linux磁盘相关的知识]] | [[cpu的线程和内核]]
+- [[linux/linux MOC|linux MOC]] - Linux 学习笔记索引
+- [[linux/linux磁盘相关的知识|linux磁盘相关的知识]] | [[linux/cpu的线程和内核|cpu的线程和内核]]
 
 ## 更新记录
 
```

## linux/linux的文件权限.md

```diff
--- original/linux/linux的文件权限.md
+++ updated/linux/linux的文件权限.md
@@ -1,4 +1,7 @@
 ---
+title: Linux 文件权限管理
+created: 2026-02-04
+updated: 2026-09-14
 tags: [linux]
 ---
 
@@ -294,5 +297,5 @@
 ```
 
 ## 相关文档
-- [[linux MOC]] - Linux 学习笔记索引
-- [[linux磁盘相关的知识]] | [[linux的LVM管理]]
+- [[linux/linux MOC|linux MOC]] - Linux 学习笔记索引
+- [[linux/linux磁盘相关的知识|linux磁盘相关的知识]] | [[linux/linux的LVM管理|linux的LVM管理]]
```

## linux/linux磁盘相关的知识.md

```diff
--- original/linux/linux磁盘相关的知识.md
+++ updated/linux/linux磁盘相关的知识.md
@@ -1,4 +1,7 @@
 ---
+title: Linux 磁盘管理
+created: 2026-02-02
+updated: 2026-12-11
 tags: [linux]
 ---
 
@@ -391,5 +394,5 @@
 ```
 
 ## 相关文档
-- [[linux MOC]] - Linux 学习笔记索引
-- [[linux的LVM管理]] | [[linux的文件权限]]
+- [[linux/linux MOC|linux MOC]] - Linux 学习笔记索引
+- [[linux/linux的LVM管理|linux的LVM管理]] | [[linux/linux的文件权限|linux的文件权限]]
```

## linux/linux系统安装教程/Ubuntu Server 安装教程.md

```diff
--- original/linux/linux系统安装教程/Ubuntu Server 安装教程.md
+++ updated/linux/linux系统安装教程/Ubuntu Server 安装教程.md
@@ -1,4 +1,5 @@
 ---
+title: Ubuntu Server 安装教程
 tags: [linux, ubuntu, 服务器, 系统安装]
 created: 2026-03-02
 updated: 2026-07-28
@@ -479,11 +480,11 @@
 ---
 
 ## 相关文档
-- [[linux MOC]] - Linux 学习笔记索引
-- [[Linux换源]] - 国内镜像源配置
-- [[linux的LVM管理]] - LVM 逻辑卷管理
-- [[linux磁盘相关的知识]] - 磁盘和分区深入理解
-- [[linux如何修改网络信息]] - Netplan 网络配置详解
+- [[linux/linux MOC|linux MOC]] - Linux 学习笔记索引
+- [[linux/Linux换源|Linux换源]] - 国内镜像源配置
+- [[linux/linux的LVM管理|linux的LVM管理]] - LVM 逻辑卷管理
+- [[linux/linux磁盘相关的知识|linux磁盘相关的知识]] - 磁盘和分区深入理解
+- [[linux/linux如何修改网络信息|linux如何修改网络信息]] - Netplan 网络配置详解
 
 ## 参考资料
 - [Ubuntu 官方下载](https://ubuntu.com/download/server)
```
