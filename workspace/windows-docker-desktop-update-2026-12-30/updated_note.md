---
tags: [docker, windows, 安装指南, wsl2, 国内网络, 镜像加速]
created: 2026-03-29
updated: 2026-12-30
---

# Windows Docker Desktop 安装指南（国内网络版）

> [!info] 概述
> **一份专门为国内网络环境设计的 Docker Desktop 安装指南**，解决无代理环境下的下载、安装、镜像拉取等问题。

---

## 快速导航

| 我想...        | 跳转章节                             |
| ------------ | -------------------------------- |
| 检查系统是否满足要求 | [[#一、安装前准备]]                     |
| 下载安装包（国内加速）  | [[#二、下载 Docker Desktop（国内加速方案）]] |
| 了解安装步骤       | [[#三、安装步骤]]                      |
| 配置镜像加速器      | [[#四、安装后配置（关键步骤）]]               |
| 解决安装失败问题     | [[#五、常见网络问题及解决方案]]               |
| 解决使用中的问题     | [[#六、使用中的常见问题]]                  |

---

## 一、安装前准备

### 1.1 系统要求

| 要求项 | 最低配置 | 推荐配置 |
|--------|---------|---------|
| **Windows 版本** | Windows 10 22H2 (19045) / Windows 11 23H2 (22631)+ | Windows 11 最新版 |
| **系统类型** | Pro/Enterprise/Education（Home 版仅支持 Linux 容器） | Pro/Enterprise |
| **内存** | 8GB | 16GB+ |
| **硬盘空间** | 官方未规定固定值，建议 20GB+ | 64GB+ (SSD) |
| **CPU 虚拟化** | 64 位 CPU + SLAT，BIOS/UEFI 启用虚拟化 | 必须启用 |
| **WSL 版本** | WSL 2.1.5 或更高 | 最新版（`wsl --update`） |

> [!warning] 关于 Windows 10
> Docker 官方只支持仍在微软维护期内的 Windows 版本。**Windows 10 已于 2025-10-14 结束支持**，如仍在使用 Windows 10，建议先升级到 Windows 11 再安装 Docker Desktop。

> [!tip] 检查 Windows 版本
> 按 `Win + R`，输入 `winver`，查看版本号

> [!note] 另外两个容易漏掉的官方要求
> - Docker 需要 Windows 的 Server（`LanmanServer`）服务启用并设为自动启动（一般系统默认已满足）。
> - 启用 Enhanced Container Isolation 等高级功能时，要求 WSL 2.6 或更高版本。

### 1.2 启用必要功能

#### 步骤 1：启用 WSL2

**🎯 比喻**：WSL2 就像是在 Windows 里装了一个「迷你 Linux 系统」，Docker 需要它来运行容器。

```powershell
# 以管理员身份运行 PowerShell

# 1. 一条命令启用所需功能并安装 WSL（默认使用 WSL 2，附带 Ubuntu）
wsl --install

# 2. 安装完成后重启电脑

# 3. 更新 WSL，并确认版本不低于 2.1.5
wsl --update
wsl --version

# 4. （可选）把新建发行版的默认 WSL 版本固定为 2
wsl --set-default-version 2
```

> [!tip] 如果 `wsl --install` 只显示帮助文本
> 说明系统里已经装过 WSL，改用 `wsl --install -d Ubuntu` 安装发行版，再执行 `wsl --update` 和 `wsl --version` 确认版本。
>
> **Docker Desktop 要求 WSL 2.1.5 或更高**，低于这个版本时先 `wsl --update` 升级；官方建议 WSL 通过 Microsoft Store 或 MSI 方式安装，更新更快。

**重启电脑后继续下一步。**

> [!info] 📚 来源
> - [WSL 安装文档 | Microsoft](https://learn.microsoft.com/zh-cn/windows/wsl/install) - 微软官方

#### 步骤 2：启用虚拟机平台（备选）

用 `wsl --install` 时通常已经自动启用虚拟机平台，这一步只在安装失败或旧系统上手动排查时使用：

```powershell
# 以管理员身份运行 PowerShell
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
```

#### 步骤 3：检查 BIOS 虚拟化

**🎯 比喻**：CPU 虚拟化就像给你的处理器开了「分身术」，让它能同时扮演多个电脑。

| CPU 品牌 | BIOS 选项名称 |
|----------|--------------|
| Intel | VT-x / Intel VT-x / Intel Virtualization Technology |
| AMD | AMD-V / SVM Mode / AMD Virtualization |

**操作步骤**：
1. 重启电脑，按 `Del` 或 `F2` 进入 BIOS
2. 找到 `Advanced` → `CPU Configuration` → 虚拟化选项
3. 设置为 `Enabled`
4. 保存并退出

> [!warning] 注意
> 不同主板 BIOS 界面不同，请根据实际情况查找

#### 步骤 4：验证准备工作

```powershell
# 检查 WSL 版本（应 ≥ 2.1.5）
wsl --version

# 检查已安装发行版及 WSL 版本
wsl --list --verbose

# 预期输出：VERSION 列应显示 2
#  NAME            STATE           VERSION
#  Ubuntu          Running         2
```

---

## 二、下载 Docker Desktop（国内加速方案）

### 2.1 问题：官方下载太慢或失败

由于 Docker 官方服务器在国外，国内直接下载经常：
- 下载速度极慢（几 KB/s）
- 下载中断
- 完全无法连接

### 2.2 解决方案 A：直接下载链接（推荐）

**使用下载工具加速**：将以下链接复制到 IDM、FDM 或迅雷中下载

| 版本                      | 下载链接                                                                         |
| ----------------------- | ---------------------------------------------------------------------------- |
| **Windows (x86_64)**    | `https://desktop.docker.com/win/main/amd64/Docker%20Desktop%20Installer.exe` |
| **Mac (Intel)**         | `https://desktop.docker.com/mac/main/amd64/Docker.dmg`                       |
| **Mac (Apple Silicon)** | `https://desktop.docker.com/mac/main/arm64/Docker.dmg`                       |

> [!note] 核对版本与校验值
> 安装包会不定期更新（截至 2026-12，最新版为 Docker Desktop 4.103.0，安装包约 620MB）。最新版本号和 SHA256 校验值请以 [Docker Desktop Release Notes](https://docs.docker.com/desktop/release-notes/) 为准；官方下载入口为 [docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop/)。

> [!tip] 推荐做法
> 1. 先尝试直接链接 + 下载工具
> 2. 如果不行，找朋友帮忙下载后通过网盘分享

### 2.3 关于第三方下载渠道

> [!warning] 注意
> Docker Desktop 安装包由 Docker 官方分发（`desktop.docker.com`）。国内软件镜像站（阿里云、清华、华为云等）通常只镜像 Linux 软件源，**并不提供 Docker Desktop 安装包**；旧教程里的 Docker Toolbox 也已停止维护。如确需使用第三方渠道，务必对照 release notes 中的 SHA256 校验文件。

### 2.4 解决方案 C：官方 Release Notes / 下载页

- [Docker Desktop Release Notes](https://docs.docker.com/desktop/release-notes/)：查看最新版本号、更新内容和 SHA256 校验值
- [Docker Desktop 下载页](https://www.docker.com/products/docker-desktop/)：官方安装包入口（Windows / macOS / Linux）

> [!note] 旧链接已失效
> 旧教程中指向 GitHub `docker/docker-desktop` 仓库的 Releases 页面已无法访问（2026-12-30 实测 404），请改用上面的官方地址。

---

## 三、安装步骤

### 3.1 安装流程图

```
┌─────────────────────────────────────────────────────────────┐
│                   Docker Desktop 安装流程                     │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐     ┌─────────────┐     ┌─────────────┐   │
│  │ 运行安装程序 │ ──→ │ 选择安装范围 │ ──→ │ 等待安装   │   │
│  │             │     │ 与后端(WSL2)│     │             │   │
│  └─────────────┘     └─────────────┘     └─────────────┘   │
│                                                   │         │
│                                                   ▼         │
│  ┌─────────────┐     ┌─────────────┐     ┌─────────────┐   │
│  │ 开始使用    │ ←── │ 接受协议    │ ←── │ 手动启动    │   │
│  │             │     │ 跳过登录    │     │ Docker Desktop│  │
│  └─────────────┘     └─────────────┘     └─────────────┘   │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### 3.2 详细安装步骤

#### 步骤 1：运行安装程序

1. 双击下载的 `Docker Desktop Installer.exe`
2. 如果 UAC 弹窗，点击「是」
3. 首次安装会询问安装范围（见步骤 2）：**4.97 起默认按当前用户安装（per-user）**，装到 `%LOCALAPPDATA%\Programs\DockerDesktop`，不需要管理员权限；只有需要给所有用户安装、使用 Hyper-V 后端或运行 Windows 容器时才选 all-users（需要管理员权限）

#### 步骤 2：配置安装选项

```
┌─────────────────────────────────────────────────────────────┐
│  Configuration                                              │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  安装范围:                                                    │
│    ○ Install for me only (per-user)    ← 默认，无需管理员权限  │
│    ○ Install for all users            ← 需要管理员权限        │
│                                                             │
│  Backend:                                                   │
│    ☑ Use WSL 2 instead of Hyper-V                           │
│      （4.97+ 直接列出 WSL 2 / Hyper-V / Docker VMM 选项；      │
│       系统只支持一种后端时会自动选中）                         │
│                                                             │
│                    [Ok]        [Cancel]                     │
└─────────────────────────────────────────────────────────────┘
```

> [!warning] 重要
> 一般电脑选 **WSL 2 后端**（最常用）。旧版安装器上可能显示「Install required Windows components for WSL 2」勾选项，**保持勾选**即可；新版安装器直接让你在下拉/列表中选择后端。

> [!note] 关于后端
> - **WSL 2**：默认推荐，需要先完成第一章的 WSL 安装。
> - **Hyper-V**：仅 all-users 安装可选，需要 Windows 专业版并开启 Hyper-V。
> - **Docker VMM**：4.97+ 新增的后端（仅 x86_64），不依赖 Hyper-V，适合不方便开启 Hyper-V 的环境。

#### 步骤 3：等待安装

安装过程可能需要几分钟到十几分钟，期间会安装 Docker 组件并配置系统服务。

#### 步骤 4：完成安装并手动启动

安装完成后点击「Close」。

> [!warning] Docker Desktop 不会在安装后自动启动
> 需要在开始菜单中搜索并打开 **Docker Desktop**。如果安装器提示需要重启（例如刚刚启用 WSL / 虚拟机平台），先重启电脑再启动。

#### 步骤 5：完成初始配置

1. 启动 Docker Desktop 后，先接受「Docker Subscription Service Agreement」（服务协议）
2. 登录界面可点击「Continue without signing in」跳过登录，本地使用不受影响
3. 完成初始向导后进入主界面

#### 步骤 6（可选）：命令行安装

熟悉命令行的用户可以直接用安装器参数完成安装：

```powershell
# 按当前用户安装 + 自动接受协议 + 使用 WSL 2 后端
Start-Process 'Docker Desktop Installer.exe' -Wait -ArgumentList 'install','--user','--accept-license','--backend=wsl-2'
```

> `--backend` 可选 `wsl-2`（默认）、`hyper-v`、`windows`、`docker-vmm`；省略 `--user` 表示 all-users 安装。

### 3.3 验证安装

```powershell
# 检查 Docker 版本
docker --version

# 运行测试容器
docker run hello-world

# 预期输出：
# Hello from Docker!
# This message shows that your installation appears to be working correctly.
```

> [!info] 📚 来源
> - [Install Docker Desktop on Windows | Docker Docs](https://docs.docker.com/desktop/setup/install/windows-install/) - Docker 官方

---

## 四、安装后配置（关键步骤）

### 4.1 配置镜像加速器（必须！）

**🎯 为什么需要**：国内访问 Docker Hub 速度极慢，甚至完全无法访问。配置镜像加速器后，拉取镜像会从国内服务器获取。

#### 方法一：GUI 配置（推荐新手）

```
┌─────────────────────────────────────────────────────────────┐
│  Docker Desktop → Settings → Docker Engine                  │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  {                                                          │
│    "builder": { ... },                                      │
│    "experimental": false,                                   │
│    "registry-mirrors": [                                    │
│      "https://docker.xuanyuan.me",                          │
│      "https://docker.1ms.run",                              │
│      "https://docker.m.daocloud.io",                        │
│      "https://free.hubfast.cn"                              │
│    ]                                                        │
│  }                                                          │
│                                                             │
│                              [Apply & Restart]               │
└─────────────────────────────────────────────────────────────┘
```

#### 方法二：命令行配置（仅 Linux 原生 dockerd）

> [!warning] ⚠️ Docker Desktop 不读取 `%USERPROFILE%\.docker\daemon.json`
>
> Docker Desktop for Windows 的 dockerd 运行在 WSL2/虚拟机里，宿主机的 `%USERPROFILE%\.docker\daemon.json` **不会被读取**（`%USERPROFILE%\.docker\` 只是 Docker CLI 的配置目录）。Windows 上请用**方法一** GUI 配置（Settings → Docker Engine → Apply & Restart）。
>
> 命令行 `daemon.json` 方式只适用于 Linux 原生 dockerd：

```bash
sudo tee /etc/docker/daemon.json > /dev/null << 'EOF'
{
  "registry-mirrors": [
    "https://docker.1ms.run",
    "https://docker.m.daocloud.io",
    "https://docker.xuanyuan.me"
  ]
}
EOF
sudo systemctl restart docker
```

#### 验证配置

```powershell
# 检查镜像加速器是否生效
docker info | Select-String "Registry Mirrors" -Context 0,5

# 预期输出：
# Registry Mirrors:
#  https://docker.xuanyuan.me/
#  https://docker.1ms.run/
```

> [!info] 📚 来源
> - [dongyubin/DockerHub（镜像源可用性列表，2026-12 更新）](https://github.com/dongyubin/DockerHub)
> - [Docker镜像加速器配置](https://juejin.cn/post/7476410894355185718) - 掘金

### 4.2 可用镜像源列表（2026-12-30 实测）

| 镜像源 | 地址 | 状态 |
|--------|------|------|
| **轩辕镜像** | `https://docker.xuanyuan.me` | ✅ 可用 |
| **毫秒镜像** | `https://docker.1ms.run` | ✅ 可用 |
| **DaoCloud** | `https://docker.m.daocloud.io` | ✅ 可用 |
| **hubfast** | `https://free.hubfast.cn` | ✅ 可用 |
| **Docker Proxy** | `https://dockerproxy.link` | ✅ 可用 |
| **1Panel** | `https://docker.1panel.live` | ⚠️ 受限（实测 403） |
| **南京大学** | `https://docker.nju.edu.cn` | ❌ 受限（实测 403） |
| **中科大** | `https://docker.mirrors.ustc.edu.cn` | ❌ 已失效 |
| **网易** | `https://hub-mirror.c.163.com` | ❌ 无法连接 |
| **简行镜像** | `https://docker.jiaxin.site` | ❌ 无法连接 |
| **DockerProxy 备用** | `https://dockerproxy.net` | ❌ 无法连接 |

> [!warning] 注意
> 镜像源可用性会变化（上表为 2026-12-30 本机实测，可用源也可能随时限流）！如果某个源不可用，请：
> 1. 自测连通性：`curl -s -o /dev/null -w "%{http_code}\n" -m 10 https://<镜像源>/v2/`，返回 401/200 说明可达，000/超时说明不可用
> 2. 尝试其他源
> 3. 搜索「Docker 镜像加速器 2026」或参考 [[DockerDesktop镜像加速器配置]] 获取更新
> 4. 持续更新的列表参考 [dongyubin/DockerHub](https://github.com/dongyubin/DockerHub)

> [!note] 厚浪镜像不能填进 registry-mirrors
> 厚浪镜像（`https://mirror.houlang.cloud`）属于「前缀重写」型加速，需要注册获取令牌并 `docker login`，**不能填进 `registry-mirrors`**，用法见 [[厚浪镜像HLmirror使用指南]]。

> [!note] 只加速 Docker Hub
> `registry-mirrors` 只对 Docker Hub（`docker.io`）生效，`ghcr.io`、`gcr.io`、`mcr.microsoft.com` 等仓库不走镜像源。

### 4.3 资源配置（可选）

根据你的电脑配置调整 Docker 资源：

```
Settings → Resources
├── Memory: 4-8GB（根据内存大小调整）
├── CPU: 2-4 核
├── Disk image location: 建议改到非系统盘
└── Swap: 2GB
```

---

## 五、常见网络问题及解决方案

### 5.1 问题分类速查表

| 问题类型 | 具体表现 | 解决方案 |
|---------|---------|---------|
| **安装包下载** | 下载慢/中断 | [[#5.2 安装包下载问题]] |
| **安装失败** | 安装过程中报错 | [[#5.3 安装失败问题]] |
| **启动失败** | Docker Engine stopped | [[#5.4 启动失败问题]] |
| **拉取镜像失败** | timeout / connection refused | [[#5.5 镜像拉取失败问题]] |

### 5.2 安装包下载问题

#### 问题：下载速度极慢或中断

**解决方案**：

```mermaid
flowchart TD
    A[下载慢/失败] --> B{有下载工具吗?}
    B -->|是| C[使用 IDM/迅雷下载直链]
    B -->|否| D{有朋友能帮忙吗?}
    D -->|是| E[让朋友下载后网盘分享]
    D -->|否| F[重试官方直链/换时段]
    C --> G{下载成功?}
    F --> G
    E --> G
    G -->|是| H[继续安装]
    G -->|否| I[考虑替代方案]
```

**替代方案**：
- [Podman Desktop](https://podman-desktop.io/) - 开源免费
- [Rancher Desktop](https://rancherdesktop.io/) - 开源免费

### 5.3 安装失败问题

#### 问题 1：WSL2 安装失败

**错误信息**：
```
WSL 2 installation is incomplete
```

**解决方案**：
```powershell
# 1. 通过命令更新 WSL（推荐）
wsl --update

# 2. 或从 GitHub 下载 WSL MSI 安装包手动安装
# https://github.com/microsoft/WSL/releases

# 3. 检查版本应 ≥ 2.1.5，然后重启电脑
wsl --version
```

> [!info] 📚 来源
> - [WSL 发布与更新 | GitHub](https://github.com/microsoft/WSL/releases) - 微软官方

#### 问题 2：Hyper-V 未启用

**错误信息**：
```
Hardware assisted virtualization and data execution protection must be enabled in the BIOS
```

**解决方案**：
```powershell
# 启用 Hyper-V（管理员 PowerShell）
Enable-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V -All

# 重启电脑
```

#### 问题 3：安装卡在「Installing」

**可能原因**：
- 系统较慢或磁盘占用高
- 杀毒软件拦截
- 系统服务冲突

**解决方案**：
1. **耐心等待**：首次安装可能需要 15-30 分钟
2. **暂时关闭杀毒软件**
3. **检查网络连接**
4. **以管理员身份运行安装程序**

### 5.4 启动失败问题

#### 问题 1：Docker Engine stopped

**表现**：Docker Desktop 启动后左下角显示红色「Engine stopped」

**解决方案**：

```powershell
# 步骤 1：检查 WSL 状态
wsl --list --verbose

# 步骤 2：重启 WSL
wsl --shutdown
# 等待 10 秒后重新启动 Docker Desktop

# 步骤 3：重置 Docker（如果上述方法无效）
# Docker Desktop → Troubleshoot → Reset to factory defaults
```

> [!info] 📚 来源
> - [Docker踩坑与解决 | 掘金](https://juejin.cn/post/7478507102039572532)

#### 问题 2：WSL2 相关错误

**错误信息**：
```
The WSL 2 Linux kernel is not installed
```

**解决方案**：
```powershell
# 更新 WSL（包含内核）
wsl --update

# 或从 GitHub 下载 MSI 安装包手动安装
# https://github.com/microsoft/WSL/releases
```

#### 问题 3：网络连接错误

**错误信息**：
```
Error: context deadline exceeded
Network failed to connect
```

**解决方案**：

```powershell
# 1. 重置网络
netsh winsock reset
netsh int ip reset

# 2. 重启电脑

# 3. 检查防火墙设置
# 确保 Docker Desktop 被允许通过防火墙
```

### 5.5 镜像拉取失败问题

#### 问题 1：timeout / connection refused

**错误信息**：
```
Error: pull access denied
timeout after 10m0s
net/http: request canceled
```

**原因**：无法连接到 Docker Hub

**解决方案**：

```powershell
# 1. 确认已配置镜像加速器
docker info | Select-String "Registry Mirrors"

# 2. 如果没有配置，参考第四章配置镜像加速器

# 3. 测试拉取
docker pull alpine:latest
```

#### 问题 2：镜像加速器不生效

**排查步骤**：

```powershell
# 1. 确认配置填在 Docker Desktop 的 GUI 里（Settings → Docker Engine）
#    Docker Desktop 不读取 %USERPROFILE%\.docker\daemon.json

# 2. 确认点了 Apply & Restart，并等 Docker 完全重启

# 3. 检查配置是否加载
docker info | Select-String "Registry Mirrors"

# 4. 确认当前 context 指向 Docker Desktop
docker context ls
```

**常见配置错误**：

```json
// ❌ 错误：缺少逗号
{
  "registry-mirrors": [
    "https://docker.1panel.live"
    "https://docker.xuanyuan.me"  // 缺少逗号！
  ]
}

// ✅ 正确
{
  "registry-mirrors": [
    "https://docker.1panel.live",
    "https://docker.xuanyuan.me"
  ]
}
```

#### 问题 3：特定镜像拉取失败

**原因**：镜像加速器可能没有该镜像

**解决方案**：

```powershell
# 方案 1：尝试其他镜像源（修改配置文件中的顺序）
# 注意：多个源按顺序尝试，排在第一的源如果连不上（域名解析失败/超时），
#       整个拉取会直接失败，不会自动回退到后面的源，所以可用的源要放前面

# 方案 2：使用完整镜像地址
docker pull docker.m.daocloud.io/library/nginx:latest

# 方案 3：使用代理（如果有）
# 参考 [[docker进行代理]]
```

> [!tip] 更多排查
> 镜像源域名解析超时导致拉取卡死的排查思路，见 [[docker镜像拉取DNS解析超时排错]]。

---

## 六、使用中的常见问题

### 6.1 磁盘空间不足

**问题**：Docker 数据占用大量磁盘空间

**解决方案**：

```powershell
# 1. 查看磁盘占用
docker system df

# 2. 清理未使用的资源
docker system prune -a

# 3. 迁移数据目录
# Settings → Resources → Advanced → Disk image location
# 改到非系统盘（如 D:\DockerData）
```

### 6.2 容器内无法访问外网

**问题**：容器内 curl/wget 访问外网失败

**原因**：镜像加速器只影响 `docker pull`，不影响容器内网络

**解决方案**：配置容器代理

```yaml
# docker-compose.yml
services:
  app:
    image: nginx
    environment:
      - HTTP_PROXY=http://宿主机IP:7890
      - HTTPS_PROXY=http://宿主机IP:7890
```

> [!tip] 详细说明
> 参考 [[镜像加速器vs代理-概念对比]] 了解镜像加速器和代理的区别

### 6.3 Docker Desktop 占用内存过高

**解决方案**：

```
Settings → Resources
├── Memory: 降低到 2-4GB
└── Swap: 增加到 4GB
```

---

## 七、完整问题排查流程

```
┌─────────────────────────────────────────────────────────────┐
│                    Docker 问题排查流程                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  问题发生                                                    │
│      │                                                      │
│      ▼                                                      │
│  ┌─────────────────┐                                        │
│  │ 1. 查看错误信息  │ ← Docker Desktop 左下角状态/日志        │
│  └────────┬────────┘                                        │
│           ▼                                                 │
│  ┌─────────────────┐    是    ┌─────────────────┐          │
│  │ 2. 是网络问题？  │ ──────→ │ 检查镜像加速器   │          │
│  └────────┬────────┘         └─────────────────┘          │
│           │ 否                                               │
│           ▼                                                 │
│  ┌─────────────────┐    是    ┌─────────────────┐          │
│  │ 3. 是WSL问题？   │ ──────→ │ wsl --shutdown   │          │
│  └────────┬────────┘         │ wsl --update     │          │
│           │ 否               └─────────────────┘          │
│           ▼                                                 │
│  ┌─────────────────┐    是    ┌─────────────────┐          │
│  │ 4. 是配置问题？  │ ──────→ │ 检查 Docker Engine│         │
│  └────────┬────────┘         │ 配置 / 重置出厂设置│         │
│           │ 否               └─────────────────┘          │
│           ▼                                                 │
│  ┌─────────────────┐                                        │
│  │ 5. 查看日志文件  │                                        │
│  │ %APPDATA%\Docker\log.txt                                │
│  └─────────────────┘                                        │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 八、与现有知识的关系

| 概念 | 关系 |
|------|------|
| [[../linux/WSL-Windows子系统forLinux]] | WSL 是 Docker Desktop 的底层运行环境 |
| [[镜像加速器vs代理-概念对比]] | 了解镜像加速器和代理的区别 |
| [[DockerDesktop镜像加速器配置]] | Mac 版镜像加速器配置 |
| [[Docker网络结构详解]] | Docker 网络原理和配置 |
| [[docker进行代理]] | Docker 容器代理详细配置 |
| [[docker容器如何更新]] | Docker 容器更新方法 |
| [[docker镜像拉取DNS解析超时排错]] | 镜像源域名解析超时导致拉取失败的排查 |
| [[厚浪镜像HLmirror使用指南]] | 前缀重写型加速（不能填 registry-mirrors） |

---

## 个人笔记

> [!personal] 💡 我的理解与感悟
>
> （此处记录个人学习心得，更新时会被保留）

---

## 参考资料

### 官方资源
- [Install Docker Desktop on Windows | Docker Docs](https://docs.docker.com/desktop/setup/install/windows-install/) - Docker 官方安装文档
- [Docker Desktop Release Notes | Docker Docs](https://docs.docker.com/desktop/release-notes/) - 版本与校验值
- [WSL 安装文档 | Microsoft](https://learn.microsoft.com/zh-cn/windows/wsl/install) - 微软官方
- [WSL 发布与更新 | GitHub](https://github.com/microsoft/WSL/releases) - 微软官方
- [Windows 10 生命周期 | Microsoft](https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro) - 确认 Windows 10 支持截止日期

### 社区资源
- [Docker安装避坑指南2025](https://eastondev.com/blog/zh/posts/dev/20251217-docker-install-guide/) - 完整安装教程
- [Windows上安装Docker并管理WSL2 Ubuntu指南](https://zhuanlan.zhihu.com/p/1950647732948697924) - 知乎专栏
- [Docker踩坑与解决 | 掘金](https://juejin.cn/post/7478507102039572532) - 常见问题解决
- [dongyubin/DockerHub](https://github.com/dongyubin/DockerHub) - 镜像源可用性列表
- [2025年12月最新Docker镜像源加速列表](https://post.smzdm.com/p/a655x5wz) - 什么值得买

### 视频教程
- [2025.07 亲测有效 配置Docker镜像加速](https://www.bilibili.com/video/BV1N53qzZEhi/) - Bilibili

---

## 更新记录

- 2026-12-30：按官方文档和本机实测更新过时内容
  - 系统要求更新为官方现行标准：Windows 10 22H2 (19045) / Windows 11 23H2 (22631)+，内存最低 8GB，WSL 2.1.5+；补充 Windows 10 已结束支持、Home 版限制和 LanmanServer 服务要求。
  - 安装步骤按 4.97+ 新安装器改写：per-user / all-users 安装模式、后端选择（WSL 2 / Hyper-V / Docker VMM）、安装后需手动启动；新增命令行安装参数。
  - 下载章节移除已 404 的 GitHub Release 链接，改为官方 Release Notes 与下载页；注明国内镜像站不提供 Docker Desktop 安装包。
  - 镜像源按 2026-12-30 实测更新：1Panel 降为受限（403），新增 hubfast、dockerproxy.link，移除无法连接的源；补充 registry-mirrors 只加速 Docker Hub、厚浪镜像不能填入等说明。
  - WSL 内核更新方式改为 `wsl --update` 与 WSL GitHub Releases。
- 2026-08-08：修正配置说明与失效镜像源
  - ⚠️ Docker Desktop for Windows **不读取** `%USERPROFILE%\.docker\daemon.json`（仅 Docker CLI 配置目录）；命令行 daemon.json 只适用于 Linux 原生 dockerd。Windows 请在 GUI `Settings → Docker Engine` 配置。
  - 移除已失效镜像源 `docker.mirrors.ustc.edu.cn` / `docker.nju.edu.cn`，新增 `docker.1ms.run`。

---

**最后更新**：2026-12-30
