# 改动映射（保留 / 修正 / 删除 / 移动 / 新增）

范围：`linux/` 轻量整理（方案 1）。除下列变化外，正文技术内容、标题、代码块、个人心得、出处与引用关系均保留。所有文件均在原位置修改，无移动、无改名。

## 保留

- 全部 52 篇的正文主体、标题层级、代码块内容、命令参数、技术结论、示例输出与参考资料。
- 现有 frontmatter 字段及取值：`tags`、`status`、`source_project`、已有 `created`、已有 `updated`；未补造 `status` / `source_project`。
- 既有系列导航的标签与顺序：GitHub 8 篇、Ubuntu 代理与 Docker 7 篇；SMB 系列全部文件均未改动。
- 既有未解析概念链接（`SCP`、`SFTP`、`密钥认证` 等）保持原目标，不猜替代。
- 表格内既有 `\|` 转义；代码块/行内代码中的 `[[ ... ]]` 不被识别或改写。
- `_index.md` 的表格结构与章节说明；命令速查表中 30+ 场景及命令内容。
- 所有图片与附件原位置（除经授权删除的 4 张无引用 PNG）。

## 修正

### 1. Frontmatter 补全（9 篇）

| 文件 | 修正 |
|---|---|
| `linux/Linux换源.md` | 新增 `title: Linux 软件源配置`、`created: 2026-02-06`；`updated: 2026-07-28` 保留 |
| `linux/Ubuntu Server SSH 配置指南.md` | 新增 `title: Ubuntu Server SSH 配置指南` |
| `linux/Ubuntu curl SSL连接问题排查.md` | 新增 `title: Ubuntu curl SSL 连接问题排查` |
| `linux/WSL-Windows子系统forLinux.md` | 新增 `title: WSL (Windows Subsystem for Linux)` |
| `linux/cpu的线程和内核.md` | 新增 `title: CPU 核心与线程`、`created: 2026-02-01` |
| `linux/linux的LVM管理.md` | 新增 `title: LVM 逻辑卷管理` |
| `linux/linux的文件权限.md` | 新增 `title: Linux 文件权限管理`、`created: 2026-02-04`、`updated: 2026-09-14` |
| `linux/linux磁盘相关的知识.md` | 新增 `title: Linux 磁盘管理`、`created: 2026-02-02`、`updated: 2026-12-11` |
| `linux/linux系统安装教程/Ubuntu Server 安装教程.md` | 新增 `title: Ubuntu Server 安装教程` |

### 2. Wikilink 归一化（31 篇有实际改写，其余 21 篇无 wikilink 或无需改写）

- 输出统一为 `[[完整 Vault 相对路径|显示别名]]`；表格行使用 `\|`，普通行使用 `|`。目标路径去掉 `.md` 后缀，保留 `#heading`。
- 解决歧义：GitHub/Ubuntu 章节中裸 `[[README|🏠 首页]]` 原先解析到 Vault 根 `README.md`，现改为对应系列 `README`；与 `workspace/` 同名副本重名的章节链接改为全路径；`_index`、`11_网络查询命令速查表` 等同名目标改为全路径。
- 解析顺序：相对路径（`./`、`../`）严格按当前文件目录解析；含 `/` 先当前目录、再 Vault 根；裸名称先同目录、再 `linux/` 内唯一、再全库唯一。实际改动文件：
  - `linux/Linux换源.md`（4 处）、`linux/Ubuntu Server SSH 配置指南.md`（2）、`linux/Ubuntu curl SSL连接问题排查.md`（8）、`linux/WSL-Windows子系统forLinux.md`（3）、`linux/cpu的线程和内核.md`（3）、`linux/linux的LVM管理.md`（3）、`linux/linux的文件权限.md`（3）、`linux/linux磁盘相关的知识.md`（3）、`linux/linux系统安装教程/Ubuntu Server 安装教程.md`（5）
  - GitHub 系列 8 篇（4/6/7/6/6/6/4/10 处）
  - Ubuntu 代理与 Docker 系列 7 篇（8/6/7/6/7/6/10 处）
  - `linux/Linux网络信息获取与概念/_index.md`（24 处）与 `01_网络信息查询概览与工具链.md`（1 处）、`11_网络查询命令速查表.md`（39 处）
  - `linux/linux MOC.md`（127 处）
  - `linux/linux常用命令/Linux 常用命令速查索引.md`（14 处）
  - `linux/linux常用命令/Linux 权限管理基础.md`（1 处）、`linux/linux常用命令/Linux 用户管理.md`（1 处）
- `linux/linux MOC.md`：第 422 行 `[[../00-索引/MOC|主索引]]` 的失效相对路径 → `[[知识库总索引 MOC|主索引]]`；原第 416 行表格内未转义 `|` 导致列数错误，已通过表格转义修正。
- `linux/Ubuntu curl SSL连接问题排查.md`：`[[软路由教程/旁路由原理详解##MASQUERADE 是什么？为什么要加？]]` 的双 `##` → `#`，并补显示别名 `旁路由原理详解 · MASQUERADE 是什么？为什么要加？`。
- `linux/linux常用命令/Linux 文件内容查看与搜索.md`：第 166 行表格内行内代码中的裸 `|` 改为 `\|`（`grep -E "err\|fail\|warn" log`），修复 `note:check` 列数错误。

### 3. MOC / 索引内容维护

| 文件 | 修正 |
|---|---|
| `linux/linux MOC.md` | 重写「最近更新」表：由 19 条改为 29 条（取 `linux/` 主入口/单篇笔记中 `updated >= 2026-07-28` 的条目，按日期降序）；新增 12 条（含 2026-12-11 `linux/linux磁盘相关的知识`、2026-09-14 `linux/linux的文件权限`、`Linux 权限管理基础` 等），移除 2 条旧于阈值的条目（`Ubuntu curl SSL连接问题排查`、`WSL-Windows子系统forLinux`）；`updated: 2026-09-18` → `2026-12-27` |
| `linux/linux常用命令/Linux 常用命令速查索引.md` | 「进阶」新增下载笔记链接；学习顺序补充 `定时任务、系统信息、日志`、`远程连接`、`用户` 的归属说明 |
| `linux/Linux网络信息获取与概念/_index.md` | 表格与正文链接全部归一化；保留原有表格说明与 `\|` 转义 |

### 4. 前/后篇双链（新增导航，25 篇）

| 组 | 文件 | 形式 |
|---|---|---|
| 常用命令 14 篇 | `Linux 文件与目录操作` → `Linux 文件内容查看与搜索` → `Linux 文本处理三剑客` → `Linux 进程管理与系统监控` → `Linux 定时任务与自动化` → `Linux 系统信息与硬件管理` → `Linux 日志管理` → `Linux 网络诊断与排障` → `Linux 远程连接与文件传输` → `Linux 权限管理基础` → `Linux 用户管理` → `Linux 磁盘与存储管理` → `Linux 软件包管理` → `Linux Shell 实用技巧` | 顶部（frontmatter 后）+ 底部各一条：`[[前篇|← 上一篇]] · [[linux/linux常用命令/Linux 常用命令速查索引|🏠 索引]] · [[后篇|下一篇 →]]`；首篇省略上一篇、末篇省略下一篇 |
| 网络信息 11 篇 | `01_网络信息查询概览与工具链` → `02_网络接口与链路层信息` → `03_IP地址与子网信息` → `04_路由表信息` → `05_DNS解析与域名信息` → `06_ARP与邻居发现` → `07_Socket连接与传输层信息` → `08_无线网络信息` → `09_网络监控与统计` → `10_抓包与协议分析基础` → `11_网络查询命令速查表` | 顶部（H1 后）+ 底部各一条：`[[上一章|← 上一章]] · [[linux/Linux网络信息获取与概念/_index|🏠 索引]] · [[下一章|下一章 →]]`；首章省略上一章、末章省略下一章 |

## 删除

- 待授权后通过 Obsidian 废纸篓删除：
  - `linux/update_plan.md`（旧已完成计划，无入链）
  - `linux/assets/linux磁盘相关的知识/file-20260202185424052.png`
  - `linux/assets/linux磁盘相关的知识/file-20260202185441540.png`
  - `linux/assets/linux磁盘相关的知识/file-20260202185455396.png`
  - `linux/assets/linux如何修改网络信息/file-20260204122916989.png`
- 草稿层面：`linux/linux MOC.md`「最近更新」表中原有 2026-03-29 的 `Ubuntu curl SSL连接问题排查`、`WSL-Windows子系统forLinux` 两行随表重写移除（不是删文件）。

## 移动

- 无。所有 52 篇保持在原目录、原文件名。

## 新增

- 25 篇常用命令/网络信息章节的前后篇导航（顶部与底部各一条）。
- `linux/linux常用命令/Linux 常用命令速查索引.md`：「进阶」新增 `[[linux/用命令文件下载（Linux-macOS）|用命令文件下载（Linux/macOS）]]`。
- `linux/linux MOC.md`：「最近更新」表新增 12 条当前活跃笔记入口（见上）。

## 发现但不在本次整改范围

- `linux/用命令文件下载（Linux-macOS）.md`：已知表格行内裸 `|` 检查错误（第 864 行附近），本次未改。
- `linux/sortspec.md`：插件配置空正文，`note:check` 会报无正文。
- `linux/linux如何修改网络信息.md`、`linux/Linux的文件系统结构.md` 等仍缺 `status` 等 frontmatter 字段；本次未补造。
- Debian 安装教程、SSH 指南等已有未解析概念链接（`SCP`、`SFTP`、`密钥认证`、`Ubuntu`、`UEFI` 等）；仅 SSH 指南因在本次修改清单内，发布预览使用 `--allow-missing` 并列出 3 条警告。
- 大量既有代码块未标注语言（`note:check` warning，非本次范围）。
- 未做跨篇合并去重（属于方案 1 之外）。
