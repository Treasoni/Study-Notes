# stale_map — Windows Docker Desktop 安装指南（国内网络版）

- 核对日期：2026-12-30
- 原文件：`docker/Windows-DockerDesktop安装指南-国内网络版.md`（`updated: 2026-08-08`）
- 工作区副本：`workspace/windows-docker-desktop-update-2026-12-30/original.md`

## 核实来源

| 编号 | 来源 | 日期/版本 | 用途 |
| --- | --- | --- | --- |
| S1 | https://docs.docker.com/desktop/setup/install/windows-install/ | 2026-12-30 抓取 | 系统要求、安装步骤、安装模式、后端、命令行参数、官方链接 |
| S2 | https://docs.docker.com/desktop/release-notes/ | 2026-12-15（4.103.0） | 最新版本、per-user 默认、4.97 后端列表、自动启动说明 |
| S3 | https://learn.microsoft.com/zh-cn/windows/wsl/install | 2026-10-23 更新 | WSL 安装/更新命令与前置条件 |
| S4 | https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro | 生命周期页 | Windows 10 支持截止 2025-10-14 |
| S5 | https://github.com/dongyubin/DockerHub | 2026-12 更新 | 社区镜像源清单（辅助参考） |
| S6 | 本机实测 `curl`（2026-12-30） | 2026-12-30 | 各镜像源 `/v2/` 与 manifest 端点状态码 |
| S7 | 仓库内既有笔记 | — | `docker镜像拉取DNS解析超时排错`、`厚浪镜像HLmirror使用指南`、`DockerDesktop镜像加速器配置` |

## 逐项核对

| 位置 | 原文要点 | 核实结果 | 处置 |
| --- | --- | --- | --- |
| frontmatter `updated` | 2026-08-08 | 本次有实质更新 | 改为 2026-12-30（`created` 保留） |
| 1.1 Windows 版本 | Windows 10 64位 (19044+) / Windows 11 | 官方现为 Windows 10 22H2 (19045)、Windows 11 23H2 (22631)+，且仅支持仍在维护期内的版本（S1）；Windows 10 已于 2025-10-14 结束支持（S4） | 修正 + 新增警示 callout |
| 1.1 系统类型 | Pro/Enterprise/Education | 官方要求条目列为 Pro/Enterprise/Education，另注明 Home 版仅能运行 Linux 容器（S1） | 修正措辞 |
| 1.1 内存 | 最低 4GB，推荐 8GB+ | 官方最低 8GB（S1） | 修正为最低 8GB，推荐 16GB+（经验值已注明） |
| 1.1 硬盘空间 | 20GB / 64GB+ | 官方页面不再给出固定数值（S1） | 保留数值但标注“官方未规定固定值”“建议” |
| 1.1 CPU 虚拟化 | 必须启用 | 官方要求 64 位 CPU、SLAT、BIOS/UEFI 启用虚拟化（S1） | 补充 SLAT |
| 1.1 WSL 版本 | 未提 | 官方要求 WSL 2.1.5+（ECI 需 2.6+）（S1） | 新增行 |
| 1.1 系统服务 | 未提 | 官方要求 LanmanServer 服务启用且自动（S1） | 新增说明 |
| 1.2 步骤1 WSL2 | `wsl --install` → `wsl --update` → `set-default-version 2` | 现行推荐仍为 `wsl --install`、`wsl --update`，用 `wsl --version` 核对版本（S3）；Store/MSI 版更新更快（S1） | 修正：补充 `wsl --version`、版本要求、已装过 WSL 的处理；`set-default-version 2` 标为可选 |
| 1.2 步骤2 虚拟机平台 | DISM 命令 | 仍有效，但 `wsl --install` 已自动启用（S3） | 保留，标注为备选/排错 |
| 1.2 步骤3 BIOS 虚拟化 | 表格与步骤 | 无变化 | 保留 |
| 1.2 步骤4 验证 | `wsl --list --verbose` | 仍有效；新增 `wsl --version` 版本核对 | 补充 |
| 2.2 直链下载 | 三条直链 | 2026-12-30 HEAD 返回 200（619,714,480 bytes，Last-Modified 2026-12-16） | 保留，补充版本/校验值提示与官方下载页 |
| 2.3 国内镜像下载 | 阿里云/清华/华为云镜像站 | 镜像站通常只提供 Linux 软件源，不提供 Docker Desktop 安装包；原表易误导（阿里云链接为已停更的 docker-toolbox） | 改写为“关于第三方下载渠道”警示 |
| 2.4 GitHub Release | github.com/docker/docker-desktop/releases | 2026-12-30 实测 404 | 替换为官方 Release Notes / 下载页，并提示旧链接失效 |
| 3.1 流程图 | 勾选 WSL2 → 等待 → 重启 → 完成配置 | 安装后不会自动启动，需手动启动并接受协议（S1/S2） | 修正框内文字 |
| 3.2 步骤1 | 双击安装、UAC | 4.97+ 默认 per-user 安装、无需管理员权限（S1/S2） | 补充安装模式说明 |
| 3.2 步骤2 安装选项 | 旧版 Configuration 框（Install required Windows components for WSL 2 / Use WSL 2 instead of Hyper-V） | 4.97+ Configuration 页列出后端选项（per-user: WSL 2 / Docker VMM；all-users: WSL 2 / Hyper-V / Docker VMM），系统只支持一种时自动选中（S1/S2） | 替换对话框示意与警示，保留旧版勾选提示 |
| 3.2 步骤3 等待安装 | “会下载 WSL2 Linux 内核更新包” | WSL 在前置步骤单独安装/更新；安装阶段为 Docker 组件与服务（S1） | 删去内核下载说法 |
| 3.2 步骤4 | “Close and restart” 重启 | 官方流程为安装后点 Close，Docker Desktop 不会自动启动，需手动打开（S1）；重启仅在启用 WSL/虚拟机平台等场景需要（S1） | 改为“完成安装并手动启动” |
| 3.2 步骤5 | 自动启动 → 接受协议 → Continue without signing in | 接受协议后应用启动（S1）；跳过登录入口保留（Docker Desktop 现有界面，未从官方文档核实措辞，标注为界面一般行为） | 保留并微调表述 |
| 3.2 | 无命令行安装 | 官方列出 `--user`、`--accept-license`、`--backend=wsl-2|hyper-v|windows|docker-vmm`（S1） | 新增步骤 6（可选） |
| 3.3 验证 | `docker --version` + hello-world | 仍适用 | 保留 |
| 4.1 GUI JSON | 1panel.live / xuanyuan / daocloud | 1panel.live 实测 403（受限）（S6）；1ms.run 在线（S6） | 替换为 xuanyuan / 1ms / daocloud / hubfast |
| 4.1 方法二 | Linux dockerd daemon.json 说明 | 仍准确（Docker Desktop 不读 `%USERPROFILE%\.docker\daemon.json`） | 保留；示例镜像源不变（均在线） |
| 4.1 验证命令 | `docker info | Select-String "Registry Mirrors"` | 命令有效 | 保留；预期输出随 JSON 调整 |
| 4.2 镜像源列表 | 1ms/1panel/xuanyuan/daocloud 可用；USTC/NJU 失效 | 2026-12-30 实测：xuanyuan 200、1ms 401（正常鉴权）、daocloud 401、free.hubfast.cn 200、dockerproxy.link 200；1panel 403、nju 403、ustc 000、163 000、jiaxin 000、dockerproxy.net 000（S6） | 按实测重写表格与说明 |
| 4.2 新增 | 无 | 厚浪镜像属前缀重写、不能填 registry-mirrors（S7）；registry-mirrors 只加速 Docker Hub（S7） | 新增两条 note |
| 4.3 资源配置 | Settings → Resources | 未变 | 保留 |
| 5.2 下载问题流程 | 含“尝试国内镜像站” | 国内镜像站不提供安装包（见 2.3） | 流程框改为“重试官方直链/换时段” |
| 5.3 问题1 WSL2 失败 | aka.ms/wsl2kernel | 该短链 301 到旧版手动安装页；现行推荐 `wsl --update` 或 WSL GitHub Releases 的 MSI（S3） | 更新命令与来源 |
| 5.3 问题2 Hyper-V | 启用 Hyper-V | 仍有效 | 保留 |
| 5.3 问题3 卡 Installing | 可能原因含“正在下载 WSL2 内核” | WSL 不再由安装器下载 | 删除该原因并改写 |
| 5.4 问题1 Engine stopped | wsl 命令与重置 | 仍有效 | 保留 |
| 5.4 问题2 内核未安装 | aka.ms 链接 | 同上，改用 `wsl --update` / GitHub Releases | 更新 |
| 5.4 问题3 网络错误 | netsh 重置 | 仍有效 | 保留 |
| 5.5 问题2 排查 | GUI 配置 + context 检查 | 仍准确 | 保留 |
| 5.5 问题3 特定镜像 | 换源、完整地址、代理 | 补充“多源按顺序尝试，第一个不可达会直接失败”及 Docker Hub 限定（S7） | 补充 |
| 6.1–6.3 | 磁盘、容器代理、内存 | 未变 | 保留 |
| 7 排查流程 | “检查 daemon.json” | Windows 上应检查 GUI 的 Docker Engine 配置 | 修正一处文字 |
| 8 与现有知识的关系 | 6 条链接 | 链接全部可解析 | 保留，新增 2 条（DNS 排错、厚浪镜像） |
| 个人笔记 | 占位 callout | 原样保留 | 保留 |
| 参考资料 | 官方/社区/视频 | 更新官方链接（新安装文档路径、Release Notes、WSL Releases、Windows 10 生命周期），新增 dongyubin/DockerHub | 更新 |
| 更新记录 / 最后更新 | 2026-08-08 | 本次更新 | 追加 2026-12-30 条目 |
| 代码块语言标识 | 11 处 ASCII/示意图无语言 | 原有警告（非本次改动范围） | 保留（未新增警告类型） |
