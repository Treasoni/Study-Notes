# 候选知识分组

仅供评审。逐组核对原文、独有内容与冲突，无需合并的来源可单独保留。

## 9a425e9cb61b35fa · 对照原文，评估合并或补充
共同线索：无可靠词项
风险：含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/Docker MOC.md
- 重合候选 · L11 Docker 知识索引 · > [!info] 概述 > 本索引整理了 Docker 相关的所有笔记，按主题分类，方便快速查找。
- 独有内容候选 · L173 更新日志 · - 2026-09-18：新增 [[SMB挂载-05-容器内挂载]]（[[SMB挂载-00-总目录|SMB/CIFS 挂载到 Linux]] 5 册系列之第 5 册：容器内直挂 CIFS 的两说并存与两条替代路径——宿主机挂载 + bind mount / 本地驱动 named volume；全册为社区经验，无 Docker 官方依据） - 2026-09-

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/sortspec.md
- 重合候选 · L15  · sortspec
- 独有内容候选 · L15  · sortspec

## 726f19b197568f79 · 对照原文，评估合并或补充
共同线索：≈配置、≈故障、1、2、3、docker、容器、常见、更新、配置、镜像、4
风险：版本或参数差异待核实：10 秒、15 分钟、1ms、30 分钟、5 分钟、75%、90%、V1、v1、v2、v2.35、v2.35.0；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/Linux-Docker与DockerCompose安装指南-国内网络版.md
- 重合候选 · L320 本章小结 · - apt 轨道三步走：装前置依赖（`ca-certificates curl`，旧教程的 `gnupg` 已用不上）→ 导入 GPG 密钥到 `/etc/apt/keyrings/` → 写入软件源并 `apt-get update`。 - 软件源推荐 deb822 格式 `docker.sources`；老教程的 `docker.list` 一行式写法同
- 独有内容候选 · L774 三、2026 年高确认可用源清单 · | 源 | 地址 | 性质 | 说明 | |------|------|------|------| | DaoCloud | `https://docker.m.daocloud.io` | 社区公益 | **主推**；老牌公益源，全协议反代可拉 `gcr.io` 等，跨地域最稳，适合兜底 | | 1Panel | `https://docker.1pan

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/Windows-DockerDesktop安装指南-国内网络版.md
- 重合候选 · L645 八、与现有知识的关系 · | 概念 | 关系 | |------|------| | [[../linux/WSL-Windows子系统forLinux]] | WSL 是 Docker Desktop 的底层运行环境 | | [[镜像加速器vs代理-概念对比]] | 了解镜像加速器和代理的区别 | | [[DockerDesktop镜像加速器配置]] | Mac 版镜像加速器配置 
- 独有内容候选 · L672 社区资源 · - [Docker安装避坑指南2025](https://eastondev.com/blog/zh/posts/dev/20251217-docker-install-guide/) - 完整安装教程 - [Windows上安装Docker并管理WSL2 Ubuntu指南](https://zhuanlan.zhihu.com/p/195064773294

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/Docker与DockerCompose命令速查.md
- 重合候选 · L19 目录 · 1. [第 1 章：初识 Docker：镜像与容器](#第-1-章初识-docker镜像与容器) - [镜像：一份可复用的「菜谱」](#镜像一份可复用的菜谱) - [容器：照着菜谱做出来的一盘菜](#容器照着菜谱做出来的一盘菜) - [日常流程：从拿菜谱到收桌子](#日常流程从拿菜谱到收桌子) - [改动要写进菜谱，而不是改那盘菜](#改动要写进菜谱而不是改
- 独有内容候选 · L19 目录 · 1. [第 1 章：初识 Docker：镜像与容器](#第-1-章初识-docker镜像与容器) - [镜像：一份可复用的「菜谱」](#镜像一份可复用的菜谱) - [容器：照着菜谱做出来的一盘菜](#容器照着菜谱做出来的一盘菜) - [日常流程：从拿菜谱到收桌子](#日常流程从拿菜谱到收桌子) - [改动要写进菜谱，而不是改那盘菜](#改动要写进菜谱而不是改

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/docker容器如何更新.md
- 重合候选 · L399 8.2.2 用 Portainer 更新 Stack（docker compose 部署） · > [!warning] 外部创建的 Stack 显示 unmanaged（未托管）怎么办 > 如果容器是你自己在本机用 `docker compose up` 创建的（没经过 Portainer），Portainer 的 Stacks 里会把它标成 **unmanaged**，不能编辑或 Update——因为 Portainer 数据库里没有这份 comp
- 独有内容候选 · L399 8.2.2 用 Portainer 更新 Stack（docker compose 部署） · > [!warning] 外部创建的 Stack 显示 unmanaged（未托管）怎么办 > 如果容器是你自己在本机用 `docker compose up` 创建的（没经过 Portainer），Portainer 的 Stacks 里会把它标成 **unmanaged**，不能编辑或 Update——因为 Portainer 数据库里没有这份 comp

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/docker容器搭建错误的知识讲解.md
- 重合候选 · L39 2. 常见场景对照表（重点） · |你改了什么|会不会重建容器|会不会重新拉镜像| |---|---|---| |只改了环境变量|✅ 会|❌ 不会| |改了端口映射|✅ 会|❌ 不会| |改了 volume|✅ 会|❌ 不会| |改了 `image:` 标签|✅ 会|⚠️ 可能会| |镜像本地不存在|—|✅ 会拉| |只是修正 YAML 拼写|✅ 会|❌ 不会|
- 独有内容候选 · L16 1. 我改正了 docker-compose.yml，再执行 docker compose up -d 会发生什么？ · Docker Compose 的行为是： 👉 **“对比当前状态 vs 新配置，最小化变更”**

## a5ec660db8a846dd · 对照原文，评估合并或补充
共同线索：≈配置、1、2、3、4、daemon、docker、≈故障、≈缓存、什么、镜像、像加
风险：版本或参数差异待核实：1ms、v2、v2.6.1；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/docker镜像拉取DNS解析超时排错.md
- 重合候选 · L159 五、经验教训 · > [!tip] 防坑清单 > 1. **看到 `lookup xxx on 127.0.0.53:53: read udp ... i/o timeout`**，先判断是「系统 DNS 层」问题，不是镜像源 403/404，别急着换源。 > 2. **失效源不要排在第一位**：镜像源可用性变化很快，失效源占首位会导致后续源没机会被尝试。 > 3. **re
- 独有内容候选 · L159 五、经验教训 · > [!tip] 防坑清单 > 1. **看到 `lookup xxx on 127.0.0.53:53: read udp ... i/o timeout`**，先判断是「系统 DNS 层」问题，不是镜像源 403/404，别急着换源。 > 2. **失效源不要排在第一位**：镜像源可用性变化很快，失效源占首位会导致后续源没机会被尝试。 > 3. **re

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/DockerDesktop镜像加速器配置.md
- 重合候选 · L426 个人笔记 · > [!personal] 💡 我的理解与感悟 > > 1. **配置方式选择**： > - Docker Desktop 统一用 GUI 配置（简单直观，且是唯一生效方式） > - 脚本/自动化场景用命令行配置，仅适用于 Linux 原生 dockerd > > 2. **镜像源管理**： > - 配置 2~4 个镜像源作为备份，Docker 会自动按顺序
- 独有内容候选 · L426 个人笔记 · > [!personal] 💡 我的理解与感悟 > > 1. **配置方式选择**： > - Docker Desktop 统一用 GUI 配置（简单直观，且是唯一生效方式） > - 脚本/自动化场景用命令行配置，仅适用于 Linux 原生 dockerd > > 2. **镜像源管理**： > - 配置 2~4 个镜像源作为备份，Docker 会自动按顺序

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/docker进行代理.md
- 重合候选 · L3 1. HTTP / SOCKS 代理（强烈推荐） · > [!tip] 相关概念 > 如果你不确定**镜像加速器**和**代理**的区别，请先阅读 [[镜像加速器vs代理-概念对比]]
- 独有内容候选 · L137 3.1 本质区别 · |对比点|HTTP 代理|SOCKS5 代理| |---|---|---| |工作层级|应用层（HTTP）|传输层（TCP/UDP）| |是否懂协议|**懂 HTTP / HTTPS**|**不关心是什么协议**| |支持范围|HTTP / HTTPS|**几乎所有 TCP**| |Docker 友好度|⭐⭐⭐⭐⭐|⭐⭐| |常见端口|7890|7891|

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/厚浪镜像HLmirror使用指南.md
- 重合候选 · L110 1.2 三类镜像加速的机制分野（核心概念节） · | 类型 | 典型形态 | 配置位置 | 覆盖哪些上游 | 你的凭据流向 | 对文件改动的要求 | | ------------------------- | ------------------------------- | ------------------------------------------------------------------
- 独有内容候选 · L769 本章小结 · - 全链路是**五步**：注册登录 → 新建令牌 → 目标机器 `docker login` → 改写镜像地址 → `docker pull`。官方教程的三步（C16）是前三步，后两步是官方在「拉取镜像」一节补的（C18）。 - **没有一步是改配置文件**。厚浪的入口只有「`docker login` + 改地址」，`daemon.json` 的 `reg

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/镜像加速器vs代理-概念对比.md
- 重合候选 · L12 Docker 镜像加速器 vs 代理 - 概念对比 · > [!warning] 订正（2026-09-14）：「镜像加速器」不止一类，本文只讲了第一类 > 本文把「镜像加速器」等同于 **Registry Mirror**（即 `daemon.json` 的 `registry-mirrors`）。但这个词目前至少指**三类机制完全不同**的东西： > > | 类型 | 配置位置 | 覆盖哪些上游 | > | 
- 独有内容候选 · L12 Docker 镜像加速器 vs 代理 - 概念对比 · > [!warning] 订正（2026-09-14）：「镜像加速器」不止一类，本文只讲了第一类 > 本文把「镜像加速器」等同于 **Registry Mirror**（即 `daemon.json` 的 `registry-mirrors`）。但这个词目前至少指**三类机制完全不同**的东西： > > | 类型 | 配置位置 | 覆盖哪些上游 | > | 

## 39c34df942d450eb · 对照原文，评估合并或补充
共同线索：≈故障、≈配置、1、2、3、4、5、6、docker、场景、实战、容器
风险：版本或参数差异待核实：90%、v0；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/Docker容器服务访问宿主机文件.md
- 重合候选 · L18 如何让 Docker 容器内部的服务控制/处理容器外或宿主机的文件 · > [!summary] 本笔记解决什么问题 > 如何让 Docker 容器内部的服务控制/处理容器外或宿主机的文件。核心思路：先选挂载方式（bind mount / named volume / tmpfs），再掌握命令行与 Compose 的挂载写法，接着解决容器内外文件的权限与属主问题，明确 docker.sock 与可写挂载的安全边界，最后结合 Do
- 独有内容候选 · L49 named volume：让 Docker 帮你管数据 · **named volume** 由 Docker 管理，位于 Docker 数据目录内，是容器持久化的首选：易备份迁移、可 CLI/API 管理、可多容器共享 [S1][S2]。生命周期上，卷独立于容器：删容器不删卷，无引用时保留，用 `docker volume prune` 清理 [S2]；空卷挂到含文件目录时，会把容器原内容预填充进卷（可用 `noc

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/Docker网络结构详解.md
- 重合候选 · L750 ✅ 推荐做法 · | 实践 | 说明 | |------|------| | **使用自定义网络** | 避免使用默认 bridge，自定义网络支持 DNS 解析 | | **按业务划分网络** | 不同安全级别的服务放在不同网络 | | **使用 Docker Compose** | 自动创建和管理网络 | | **固定重要服务 IP** | 数据库等核心服务使用固定 IP
- 独有内容候选 · L875 社区资源 · - [深入理解Docker网络：Bridge、Host、Overlay与None模式详解](https://www.cnblogs.com/jzssuanfa/p/19285156) - 博客园 - [喂饭级教程！Docker容器网络配置全攻略](https://cloud.tencent.com/developer/article/2644606) - 腾

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/docker里的GID和UID.md
- 重合候选 · L255 第 5 章：常见坑 · | 坑 | 现象 | 正确做法 | | --- | --- | --- | | `PUID=0` / `PGID=0` | 等于没设置，而且更糟——等于明确告诉镜像「用 root 跑」 | 填 `id -u` / `id -g` 的真实值 | | 改了 PUID，旧文件属主没变 | 启动脚本只 `chown` 它自己管的几个目录，存量文件不一定覆盖 | 手动
- 独有内容候选 · L255 第 5 章：常见坑 · | 坑 | 现象 | 正确做法 | | --- | --- | --- | | `PUID=0` / `PGID=0` | 等于没设置，而且更糟——等于明确告诉镜像「用 root 跑」 | 填 `id -u` / `id -g` 的真实值 | | 改了 PUID，旧文件属主没变 | 启动脚本只 `chown` 它自己管的几个目录，存量文件不一定覆盖 | 手动

## e877d2b07e88609a · 对照原文，评估合并或补充
共同线索：≈故障、≈配置、1、2、3、什么、4、docker、≈缓存、官方、这个、5
风险：版本或参数差异待核实：5 秒、v1.3.4、v13、v2、v22、v24、v26、v3、v3.0、v4、v5、v6；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/GHCR 推送镜像权限配置.md
- 重合候选 · L686 4.2 每个 action 在做什么 · - **`permissions:` 块**：`contents: read` + `packages: write` 缺一不可。第一章讲过「未列出即 none」——只写 `packages: write` 会让 `contents` 变 none，checkout 直接失败。 - **`IMAGE_NAME: ${{ github.repository }
- 独有内容候选 · L940 本章小结 · - 最高频根因是 **bootstrap 死结**：首次推送部分成功留下「孤立私有包」，后续报错从 `create_package` 变成 `write_package`。修复是删孤立包重跑，或包设置里 Manage Actions access 授权仓库；预防只需一行 OCI label。 - 报错对照表覆盖 7 类常见失败，核心是分清 `create_p

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/github文件直链方式.md
- 重合候选 · L64 3.2  GitHub 文件 → 右键「复制 raw 链接」 · 1. 打开 GitHub 仓库 2. 点进某个文件（如 `index.json`） 3. 点 **Raw** 4. 浏览器地址栏里的 URL 👉 就是 `raw.githubusercontent.com/...`
- 独有内容候选 · L58 3.1  开源项目**官方提供** · 👉 Tachiyomi、LunaTV、各类插件系统都**只认 raw 链接**

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/使用DockerCompose部署Misskey.md
- 重合候选 · L1370 本章小结 · - **`url` 是本章的重心，也是整篇笔记风险最高的一个字段。** 它默认是占位符 `https://example.tld/`，必须改成「用户浏览器地址栏里应该看到的地址」；写错会导致**无法注册**（客户端连不上 API），而**启动后改动极可能导致联邦完全损坏**——唯一的成功案例发生在 Firefish（非 Misskey）上，靠多个自定义脚本操
- 独有内容候选 · L1998 第六章来源 · [^c6-1]: S01「Updating Misskey」：When updating, be sure to check the release notes and review any changes and whether additional steps are required (usually none) in advance. [^c6-2]

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/如何搭建漫画库.md
- 重合候选 · L99 1.4 第 2 步：写 docker-compose.yml · | 这一行 | 作用 | 要改吗 | | --- | --- | --- | | `image: ...:stable` | 用官方**稳定版**镜像 | 不用改。想要最新界面 / 功能可换 `:preview` | | `container_name: suwayomi` | 给容器起固定名字，方便 `docker logs suwayomi` | 可改可
- 独有内容候选 · L99 1.4 第 2 步：写 docker-compose.yml · | 这一行 | 作用 | 要改吗 | | --- | --- | --- | | `image: ...:stable` | 用官方**稳定版**镜像 | 不用改。想要最新界面 / 功能可换 `:preview` | | `container_name: suwayomi` | 给容器起固定名字，方便 `docker logs suwayomi` | 可改可

## 49c2dd6414c17881 · 对照原文，评估合并或补充
共同线索：≈配置、docker、musictagweb、≈故障、乐标、乐管、关笔、实战、战笔、标签、相关、笔记
风险：版本或参数差异待核实：1 分钟、3 分钟、3分钟、V1、V2、V3.0、v2、v7；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/MusicTagWeb音乐标签/MusicTagWeb-00-总目录.md
- 重合候选 · L32 分册导航 · | 册 | 标题 | 解决什么问题 | |---|---|---| | 1 | [[docker/MusicTagWeb音乐标签/MusicTagWeb-00-总目录#项目定位与能力边界|MusicTagWeb-01-项目定位与能力边界]] | 它解决什么问题、V1/V2 定位差别、能力边界与许可证要点。 | | 2 | [[MusicTagWeb-02-部署]] | 三个挂载卷、端口、重启策略、默认凭据，以及 NAS 差异小节（2.6）。 | | 3 | [
- 独有内容候选 · L32 分册导航 · | 册 | 标题 | 解决什么问题 | |---|---|---| | 1 | [[docker/MusicTagWeb音乐标签/MusicTagWeb-00-总目录#项目定位与能力边界|MusicTagWeb-01-项目定位与能力边界]] | 它解决什么问题、V1/V2 定位差别、能力边界与许可证要点。 | | 2 | [[MusicTagWeb-02-部署]] | 三个挂载卷、端口、重启策略、默认凭据，以及 NAS 差异小节（2.6）。 | | 3 | [

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/MusicTagWeb音乐标签/MusicTagWeb-01-项目定位与能力边界.md
- 重合候选 · L140 1.8 本章的已知信息缺口 · > [!summary] 小结 > - 它是自托管的 Web 版音乐元数据编辑器：文件留在 NAS / 远程服务器上，你在浏览器里改。 > - 核心动作叫「刮削」——联网查资料再写回本地文件，**不下载音乐本体**。 > - V2 是超集定位（官方称包含 V1 全部功能），容器端口 8002 且无需 `command: /start`，且**必须激活**；V
- 独有内容候选 · L109 1.6 许可证与免责声明要点 · - **许可证**：基于 GPL V3.0 发行，并附有补充协议，冲突时以补充协议为准。 - **禁止商业用途**：原文为「禁止任何形式的商业用途，包括但不仅限于售卖/打赏/获利」。 - **版权数据 24 小时规则**：过程中可能产生版权数据（图像、音频、名字、歌词等），使用者「务必在 24 小时内清除」——刮回来的封面、歌词正属此类。 - **准确性**

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/MusicTagWeb音乐标签/MusicTagWeb-02-部署.md
- 重合候选 · L294 三个容易踩的细节 · 1. **反向代理报 csrf 错误**：官方原文「如果你反向代理页面进去报错 csrf 错误，请用局域网地址进入。」[^c2-d3] 也就是说，先用内网地址把初始化做完。 2. **Subsonic 密码**：官方说「如果需要修改 Subsonic 的默认账号密码，也请在登录后进行操作」，并提醒修改后可能需要重新登录、页面没刷出来就刷新[^c2-d3]。凭
- 独有内容候选 · L359 飞牛 fnOS（以截图为准） · > [!warning] fnOS 截图自身有缺陷，照容器路线走必须自查 > **「高级设置」里配了 2 条卷映射（`/app/media` 与 `/app/data`），但紧接着的「确认信息」汇总页只剩 1 条**——`/app/data` 那一行不见了。这是截图本身的差异，不是阅读误差；对比之下 Compose 路线的 YAML 明确带 2 条卷。[截图

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/MusicTagWeb音乐标签/MusicTagWeb-03-首次登录与激活.md
- 重合候选 · L184 官方 host 建议 vs 社区实测相反 · > [!summary] 本章小结 > - 默认凭据 `admin/admin`；主界面在 `http://<ip>:8002`，后台入口为 `/admin`——但 V2 手册未明确 `/admin`。 > - 改密在登录后的管理界面，官方标注「可选」；反向代理进不去（csrf 或 403）时，官方两条口径都指向改用局域网地址。 > - Subsonic 密
- 独有内容候选 · L163 3.6 激活没反应时，官方怎么归因 · | 现象 | 官方归因 | 官方给出的动作 | | --- | --- | --- | | 激活后无提示、无响应 | 「激活时需向激活服务器发送认证验证，容器内网络不通导致无响应」 | 把网络模式改为 host（「需要占用 8001、8002、9001 端口，启动失败查看端口占用情况」），或让 bridge 能访问外部网络 | | 提示「请矫正服务时间，验证

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/MusicTagWeb音乐标签/MusicTagWeb-04-刮削与标签编辑.md
- 重合候选 · L201 4.8 本章小结与下一章 · > [!summary] 本章要点 > - **写入位置是本项目最容易踩的隐形坑**：本地音乐与 webdav 音乐各自可在「写入元数据（改文件本体、影响做种）」和「写入数据库（只有 mtw 的 Subsonic 端可见）」之间二选一[^c4-t11]。 > - **V2 有三种刮削**：手动（自定义改）、自动（选目录后由标签源批量匹配）、后台（固定目录、每
- 独有内容候选 · L201 4.8 本章小结与下一章 · > [!summary] 本章要点 > - **写入位置是本项目最容易踩的隐形坑**：本地音乐与 webdav 音乐各自可在「写入元数据（改文件本体、影响做种）」和「写入数据库（只有 mtw 的 Subsonic 端可见）」之间二选一[^c4-t11]。 > - **V2 有三种刮削**：手动（自定义改）、自动（选目录后由标签源批量匹配）、后台（固定目录、每

## 09aa65866b64c30a · 对照原文，评估合并或补充
共同线索：≈配置、≈故障、1、2、3、4、5、6、docker、musictagweb、乐标、乐管
风险：版本或参数差异待核实：1 分钟、3 分钟、5 分钟、V1、V2、v2、v2.6.0；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/MusicTagWeb音乐标签/MusicTagWeb-05-整理与批处理.md
- 重合候选 · L212 5.6 在后台刮削里，「整理 / 转移文件」是必选项 · > [!summary] 本章小结 > - 本章五项操作都会真的动文件本体：整理文件夹（元数据 → 目录）、简繁体转换、拆分文件名称（文件名 → 元数据）、切割音轨（CUE + 整轨 → 分轨）、批量重命名（正则或变量 → 新文件名）。 > - 整理文件夹的**分组键字段**与**同名冲突策略**官方均未写明（`未取到`），建议先在测试目录跑一遍。 > - 
- 独有内容候选 · L136 5.4 切割音轨：先自己把 ffmpeg 放进去 · > [!warning] 本节的三处缺口 > **第一，界面级完整步骤 `未取到`。** 页面只讲 ffmpeg 怎么装，**没写**切割时在界面上选什么、CUE 和音频文件怎么配对、输出目录落在哪。 > **第二，整轨原文件是否保留 `未取到`。** 切完之后原来那个大文件是留着还是删掉，页面未提及。动手前请自行确认或先备份——这正好呼应本章开头的备份建议

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/MusicTagWeb音乐标签/MusicTagWeb-06-附录A-播放侧与生态.md
- 重合候选 · L196 附录 A 小结 · - **服务端自带**：连站点 IP 加 8002；密码在后台 subsonic 用户里，改「api token」即是改密码，改完重新登录刷新；**默认凭据官方未给出**。 - **客户端清单取两页并集**：跨平台「音流 / 箭头音乐」，其余四类两页一致。 - **音乐收藏是中间层**：必须手动「导入收藏」；清记录走「删除不存在收藏」，而「删除文件夹」会连收
- 独有内容候选 · L196 附录 A 小结 · - **服务端自带**：连站点 IP 加 8002；密码在后台 subsonic 用户里，改「api token」即是改密码，改完重新登录刷新；**默认凭据官方未给出**。 - **客户端清单取两页并集**：跨平台「音流 / 箭头音乐」，其余四类两页一致。 - **音乐收藏是中间层**：必须手动「导入收藏」；清记录走「删除不存在收藏」，而「删除文件夹」会连收

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/MusicTagWeb音乐标签/MusicTagWeb-07-附录B-进阶配置.md
- 重合候选 · L262 B.4.3 三种升级方式（含 `down -v` 警告） · > [!warning] `docker-compose down -v` 会连卷一起删 > 原页区分两条命令：`docker-compose down` 只清理「容器、网络但不包括卷（数据持久化存储）」；「若要连同卷一起删除，请添加 -v 选项：`docker-compose down -v`」。紧接的提醒是「确保所有重要数据都已正确挂载到持久化存储上，防
- 独有内容候选 · L323 B.6 升级前检查清单 · 1. **先备份 `/app/data`**：整目录打包到容器外另存一份。 2. **确认卷映射未变**：核对 `/app/media`、`/app/data`、`/app/download` 三条挂载仍在、左侧值未改。 3. **升级后立刻验证封面**：#546 的现象正是升级后才暴露。 4. **保留旧镜像**：自动更新会「清理旧版本镜像」[^cB-n9

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/MusicTagWeb音乐标签/MusicTagWeb-08-附录C-排错与FAQ.md
- 重合候选 · L298 参考来源 · [^cC-f1]: V2 官方手册《常见问题》FAQ（14 条）——https://xiers-organization.gitbook.io/music-tag-web-v2/chang-jian-wen-ti.md [^cC-f2]: V2 官方手册《激活码激活失败、无响应》（情况 1–3）——https://xiers-organization.git
- 独有内容候选 · L249 C.12 官方没说、issue 也没结论的事 · - **没有官方 changelog。** GitBook 站点树里根本没有版本变更记录页，所以哪个版本修了哪个 bug 无法官方核对——`#377` 那句「2.4.2 修复了」只存在于 issue 回复里[^cC-f14]。 - **`#198` 的真实教训（官方回复是错的）：** 作者原话是「更多的内存试试，v2 要占用 600 多」，但真根因是**用户

## 6b0c840de6e17c29 · 对照原文，评估合并或补充
共同线索：≈配置、docker、openlist、rclone、webdav、关笔、实战、战笔、挂载、盘挂、相关、笔记
风险：版本或参数差异待核实：30 分钟、30分钟、60 分钟、V3、V4、v3.42.0、v4.1.0；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/OpenList网盘挂载/OpenList网盘挂载-00-总目录.md
- 重合候选 · L135 延伸阅读（同 vault 内的相关笔记） · - [[Docker容器服务访问宿主机文件]] —— 第 5 册同题：容器怎么读到宿主机上的文件 - [[docker里的GID和UID]] —— 第 5 册「运行身份」一节的同题笔记 - [[Docker与DockerCompose命令速查]] —— 第 1 册用到的 Docker / Compose 命令速查 - [[Docker网络结构详解]] —— 
- 独有内容候选 · L109 已知缺口与待核实 · | 编号 | 内容 | |---|---| | Q1 | 是否存在**全局**的"开启 WebDAV"开关（倾向"没有"，但没有官方明文） | | Q2 | `/dav/<挂载路径>` 这个路径结构是否为官方定义（属推断） | | Q3 | rootful Docker 下 `--user 0:0` 的确切含义，及其与镜像内 `openlist(1001)`

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/OpenList网盘挂载/OpenList网盘挂载-01-OpenList部署.md
- 重合候选 · L325 本章小结 · - 镜像名固定 `openlistteam/openlist`；标签分「稳定（`latest` / `v*.*.*`）/ 开发（`beta`）」，`-aio` / `-ffmpeg` / `-aria2` 是预装环境后缀，`-lite` 是另一回事的精简镜像。 - 必须显式映射的是 `-p 5244:5244` 与容器内 `/opt/openlist/dat
- 独有内容候选 · L153 三种合法的运行身份写法 · > [!tip] 大白话 > 把「运行身份」想成进大楼刷的工牌。`v4.1.0` 之后，大楼换了门禁系统：不再让你在门口用 `PUID=0` 之类的纸条声明身份，而是楼里**固定预置了一张工牌**，编号 1001，名叫 `openlist`。这个进程刷卡进你的文件柜——如果文件柜（宿主机映射目录）的锁只认别人，它就打不开，所以官方要你「自己处理权限」。三种写

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/OpenList网盘挂载/OpenList网盘挂载-02-网盘聚合.md
- 重合候选 · L233 必填：`Root folder path`（中文界面「根文件夹ID」） · > [!warning] 注意"本机"是容器视角（本笔记的编排说明，非官方示例） > 官方只说"挂载**本机**的目录"。第 1 章我们是把 OpenList 跑在 Docker 容器里的，所以这里的"本机"指的是 **OpenList 进程所在的环境（容器内部）**，而不是你按下鼠标的那台 Windows。官方本地驱动页**完全没有涉及容器场景**，所以这
- 独有内容候选 · L325 本章小结 · - OpenList 的存储是**逐条手动添加**的模型；每条存储的 `Mount Path` 同时是**唯一标识 / 对外展示名 / 挂载位置**，填 `/` 表示挂到根目录。 - 两条硬约束各有官方报错原文：留空报 `Key: 'Storage.MountPath' Error: ... 'required' tag`（页面出现两次，`Error:` 后

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/OpenList网盘挂载/OpenList网盘挂载-03-WebDAV服务.md
- 重合候选 · L171 本章小结 · - WebDAV 是 HTTP 的扩展集；OpenList 自身即可充当 WebDAV 服务器，无需另装服务端。 - 启用 WebDAV 不是打开某个全局开关，而是在 `用户 => 权限` 里给特定用户开权限项。 - `WebDAV 读取` 管查看 / 读取 / 播放；`WebDAV 管理` 管写入；但**只开"管理"不够**，计划做的写操作对应的具体权限（
- 独有内容候选 · L171 本章小结 · - WebDAV 是 HTTP 的扩展集；OpenList 自身即可充当 WebDAV 服务器，无需另装服务端。 - 启用 WebDAV 不是打开某个全局开关，而是在 `用户 => 权限` 里给特定用户开权限项。 - `WebDAV 读取` 管查看 / 读取 / 播放；`WebDAV 管理` 管写入；但**只开"管理"不够**，计划做的写操作对应的具体权限（

## f93548ee30b2b7a0 · 对照原文，评估合并或补充
共同线索：≈故障、≈配置、≈缓存、1、2、3、4、5、6、7、docker、openlist
风险：版本或参数差异待核实：1 分钟、10 秒、30 分钟、5 分钟、5 秒、V3、V4、v1.60、v3.42.0、v4.1.0；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/OpenList网盘挂载/OpenList网盘挂载-04-Rclone挂载.md
- 重合候选 · L859 本章小结 · - `rclone mount` 用 **FUSE** 把云存储变成本地文件系统；FUSE 由内核模块 `fuse.ko`、用户态库 `libfuse.*`、挂载工具 `fusermount` 三件套组成，`fusermount` 以 setuid root 安装并对非特权挂载自动加 `nosuid` + `nodev`。 - 远端配置的关键是 `type 
- 独有内容候选 · L392 本章主坑：`--vfs-cache-mode` 四档选型 · - **`off`**：读写都直连远端，磁盘占用为 0。代价是一组操作被明确禁掉：不能同时以读写方式打开、以写方式打开不能 seek、已存在文件以写方式打开必须带 `O_TRUNC`、`O_APPEND` / `O_TRUNC` 被忽略，以及最伤的一条——**上传失败不能重试**（一次网络抖动就可能导致写失败且不自动补偿）。适合只读为主、或写入量小且能容忍偶

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/OpenList网盘挂载/OpenList网盘挂载-05-Docker映射.md
- 重合候选 · L487 本章小结 · - **本章只能用 bind mount。** 官方明文：需要从宿主机访问这些文件时 volume 不是好选择，因为 volume 完全由 Docker 管理；需要容器与宿主机同时访问时应使用 bind mount。第 4 章的 rclone 挂载点是宿主机上已存在的 FUSE 挂载，Docker 造不出对应的 volume，所以选 bind mount 是
- 独有内容候选 · L487 本章小结 · - **本章只能用 bind mount。** 官方明文：需要从宿主机访问这些文件时 volume 不是好选择，因为 volume 完全由 Docker 管理；需要容器与宿主机同时访问时应使用 bind mount。第 4 章的 rclone 挂载点是宿主机上已存在的 FUSE 挂载，Docker 造不出对应的 volume，所以选 bind mount 是

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/OpenList网盘挂载/OpenList网盘挂载-06-排障速查.md
- 重合候选 · L109 6.5 第 4 章段：mount 不成功、不生效、不刷新 · | 症状 | 原因 | 动作 | 来源 | | --- | --- | --- | --- | | `rclone mount` 直接失败 | 挂载点不合规。官方要求挂载点是**已存在的空目录** | `mkdir` 一个空目录再挂；非空目录默认拒绝，需要时用 `--allow-non-empty`（官方注明"不支持 Windows"） | S06「Moun
- 独有内容候选 · L109 6.5 第 4 章段：mount 不成功、不生效、不刷新 · | 症状 | 原因 | 动作 | 来源 | | --- | --- | --- | --- | | `rclone mount` 直接失败 | 挂载点不合规。官方要求挂载点是**已存在的空目录** | `mkdir` 一个空目录再挂；非空目录默认拒绝，需要时用 `--allow-non-empty`（官方注明"不支持 Windows"） | S06「Moun

## 2c8ae626e02704b9 · 对照原文，评估合并或补充
共同线索：≈故障、≈配置、≈缓存、docker、slskd、soulseek、≈并发、≈重连、托管、自托、1、2
风险：版本或参数差异待核实：100%、2.5 秒、3 秒、5 秒、500 毫秒、500ms、60 分钟、60 秒、v0、v4、v6、v7；含否定或限制条件，核对是否存在冲突

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/slskd自托管Soulseek客户端/README.md
- 重合候选 · L52 读之前值得知道的三件事 · 1. **官方没有 Web UI 操作文档。** 官方 `docs/` 目录下 9 篇正文全是部署、配置、网络与排错，没有任何一篇讲界面怎么点。本分册第 3 章的界面部分因此以**前端源码**为取证依据，正文里按「官方原文（已回源）」「源码可读（已取证）」「源码可读，实际效果需自测」三级标注可信度。 2. **Soulseek 是 P2P 网络，技术之外的责
- 独有内容候选 · L52 读之前值得知道的三件事 · 1. **官方没有 Web UI 操作文档。** 官方 `docs/` 目录下 9 篇正文全是部署、配置、网络与排错，没有任何一篇讲界面怎么点。本分册第 3 章的界面部分因此以**前端源码**为取证依据，正文里按「官方原文（已回源）」「源码可读（已取证）」「源码可读，实际效果需自测」三级标注可信度。 2. **Soulseek 是 P2P 网络，技术之外的责

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/slskd自托管Soulseek客户端/01 部署与运行.md
- 重合候选 · L1343 1.14 本章常见坑 · | 坑 | 症状 | 处理与出处 | | --- | --- | --- | | **三种身份模式混用** | 容器启动即 `exit 1`，日志出现 `PUID/PGID are set but the container is running as a non-root user` | 二选一，不要同时给 `--user`、`PUID`/`PGID`；见
- 独有内容候选 · L1343 1.14 本章常见坑 · | 坑 | 症状 | 处理与出处 | | --- | --- | --- | | **三种身份模式混用** | 容器启动即 `exit 1`，日志出现 `PUID/PGID are set but the container is running as a non-root user` | 二选一，不要同时给 `--user`、`PUID`/`PGID`；见

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/slskd自托管Soulseek客户端/02 账号与共享机制.md
- 重合候选 · L693 2.7 本章常见坑 · | 坑 | 症状 | 处理与出处 | | --- | --- | --- | | **把社区 autoban 阈值写成官方规则** | 读者以为「必须共享 N 个文件」是官方要求 | 三层必须分开写：① 服务器规则无门槛，② 对端用户自设阈值属社区惯例，③ slskd 的 `leechers` 组是限速不是封禁；见 §2.2 | | **把「必须先用官方客户
- 独有内容候选 · L693 2.7 本章常见坑 · | 坑 | 症状 | 处理与出处 | | --- | --- | --- | | **把社区 autoban 阈值写成官方规则** | 读者以为「必须共享 N 个文件」是官方要求 | 三层必须分开写：① 服务器规则无门槛，② 对端用户自设阈值属社区惯例，③ slskd 的 `leechers` 组是限速不是封禁；见 §2.2 | | **把「必须先用官方客户

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/slskd自托管Soulseek客户端/03 日常使用与配置详解.md
- 重合候选 · L1112 3.10 本章常见坑 · | 坑 | 出处与处理 | | --- | --- | | **M1**：把 `remote_configuration` 的两种口径单向取信（只留 README 的 `=true`，或只留 `false` + 安全警告） | M1；**本分册的并列呈现唯一落点是 [[04 安全与进阶速览#4.1 默认凭据与远程配置]]**，本章 §3.8 只指路，不做并列
- 独有内容候选 · L1112 3.10 本章常见坑 · | 坑 | 出处与处理 | | --- | --- | | **M1**：把 `remote_configuration` 的两种口径单向取信（只留 README 的 `=true`，或只留 `false` + 安全警告） | M1；**本分册的并列呈现唯一落点是 [[04 安全与进阶速览#4.1 默认凭据与远程配置]]**，本章 §3.8 只指路，不做并列

### /Users/zhqznc/Documents/项目/workspace/docker-consolidation/recovered/docker/slskd自托管Soulseek客户端/04 安全与进阶速览.md
- 重合候选 · L535 4.9 本章常见坑 · | 坑 | 症状 | 处理与出处 | | --- | --- | --- | | **以为「配置了 VPN 集成，流量就会走 VPN」** | VPN 开着，但流量实际走了明文出口 | 集成**不改变路由**；路由靠 `network_mode: service:gluetun` 共享网络命名空间保证；见 §4.5、`docs/config.md:1207-
- 独有内容候选 · L535 4.9 本章常见坑 · | 坑 | 症状 | 处理与出处 | | --- | --- | --- | | **以为「配置了 VPN 集成，流量就会走 VPN」** | VPN 开着，但流量实际走了明文出口 | 集成**不改变路由**；路由靠 `network_mode: service:gluetun` 共享网络命名空间保证；见 §4.5、`docs/config.md:1207-
