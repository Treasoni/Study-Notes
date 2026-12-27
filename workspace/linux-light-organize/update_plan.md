# Linux 笔记轻量整理计划

- 模式：`note-updater` / `reorganize`
- 授权范围：用户选择的方案 1「轻量整理（推荐）」——清理 `update_plan.md` 与孤立图片、补全 frontmatter、统一 MOC 与索引链接、补前/后篇双链；全部原位修改，不改文件名和位置。
- 工作区：`workspace/linux-light-organize/`
- 原文副本：`workspace/linux-light-organize/original/<Vault 相对路径>`（52 份，byte-exact）
- 草稿：`workspace/linux-light-organize/updated/<Vault 相对路径>`（52 份）
- 目标库根：`/Users/zhqznc/Documents/项目`（Obsidian Vault：`项目`）
- 审阅方式：按用户偏好采用集中预览后一次性确认；自动生成草稿和预览，不代替用户授权覆盖与删除。
- 写入时间：2026-12-27（CST）

## 修改边界

### 纳入修改的 52 篇（原位覆盖，不移动、不改名）

1. **Frontmatter 补全（9 篇）**：只补 `title`、缺失的 `created`/`updated`；保留原有字段、tags、created/updated 值，不编造 `status` / `source_project`。
   - `linux/Linux换源.md` → `title: Linux 软件源配置`、`created: 2026-02-06`
   - `linux/Ubuntu Server SSH 配置指南.md` → `title: Ubuntu Server SSH 配置指南`
   - `linux/Ubuntu curl SSL连接问题排查.md` → `title: Ubuntu curl SSL 连接问题排查`
   - `linux/WSL-Windows子系统forLinux.md` → `title: WSL (Windows Subsystem for Linux)`
   - `linux/cpu的线程和内核.md` → `title: CPU 核心与线程`、`created: 2026-02-01`
   - `linux/linux的LVM管理.md` → `title: LVM 逻辑卷管理`
   - `linux/linux的文件权限.md` → `title: Linux 文件权限管理`、`created: 2026-02-04`、`updated: 2026-09-14`
   - `linux/linux磁盘相关的知识.md` → `title: Linux 磁盘管理`、`created: 2026-02-02`、`updated: 2026-12-11`
   - `linux/linux系统安装教程/Ubuntu Server 安装教程.md` → `title: Ubuntu Server 安装教程`

2. **MOC 与索引（3 篇）**
   - `linux/linux MOC.md`：全部 wikilink 归一化为 Vault 相对完整路径 + 显示别名；修复 `../00-索引/MOC` → `知识库总索引 MOC`；表格内 `|` 转义为 `\|`；重写「最近更新」表（按 frontmatter `updated` 日期取 ≥ 2026-07-28 的 29 条，降序）；`updated` → 2026-12-27。
   - `linux/linux常用命令/Linux 常用命令速查索引.md`：链接归一化为完整路径 + 别名；「进阶」新增 `linux/用命令文件下载（Linux-macOS）` 独立笔记项；更新建议学习顺序（补入定时任务/系统信息/日志、远程连接与用户管理）。
   - `linux/Linux网络信息获取与概念/_index.md`：全部 wikilink 归一化为完整路径 + 别名，保留表格 `\|` 转义。

3. **前/后篇导航（25 篇）**
   - `linux/linux常用命令/` 14 篇（不含速查索引）：在 frontmatter 后、正文首段前及文末各插入一条统一导航（上一页 · 索引 · 下一页）；顺序为主章 1→14。
   - `linux/Linux网络信息获取与概念/` 11 篇：在 H1 后及文末各插入统一导航（上一章 · 索引 · 下一章）；顺序为 01→11。
   - `linux/GitHub 国内网络连接超时解决方案/`（8 篇）与 `linux/Ubuntu服务器配置代理与Docker出网/`（7 篇）：保留既有导航结构，只把全部 wikilink（含 `README` 目标）归一化为完整路径，消除根目录 `README.md` 歧义；不新增或删除导航行。

4. **链接归一化（覆盖全部 52 篇涉及的 wikilink）**
   - 规则：跳过 YAML frontmatter、围栏代码块与行内代码；相对链接先按当前目录解析，含 `/` 的链接依次按当前目录、Vault 根解析，裸名称先同目录、再 `linux/` 内唯一 basename、再全库唯一；无法解析的既有失效链接保持原样。
   - 输出：`[[Vault 相对完整路径|显示别名]]`（普通行），表格行保留 `\|`；原有别名优先保留，无别名时用目标 basename。
   - 特例：`linux/Ubuntu curl SSL连接问题排查.md` 的 `[[软路由教程/旁路由原理详解##...]]` 双 `##` 修正为单 `#` 并补显示别名。
   - `linux/linux常用命令/Linux 文件内容查看与搜索.md:166`：修复表格单元格内行内代码 `grep -E "err|fail|warn" log` 的裸 `|` 拆列错误（转义为 `\|`），仅此一处内容格式修复。

### 删除清理（5 项，待授权后通过 Obsidian 回收站执行）

| 路径 | 类型 | 依据 |
|---|---|---|
| `linux/update_plan.md` | 已完成的旧整理计划 | 9 行旧计划，全库无入链 |
| `linux/assets/linux磁盘相关的知识/file-20260202185424052.png` | 孤立图片 | 全库（含 .md/.canvas）无引用 |
| `linux/assets/linux磁盘相关的知识/file-20260202185441540.png` | 孤立图片 | 同上 |
| `linux/assets/linux磁盘相关的知识/file-20260202185455396.png` | 孤立图片 | 同上 |
| `linux/assets/linux如何修改网络信息/file-20260204122916989.png` | 孤立图片 | 同上（该笔记实际引用根 `assets/linux如何修改网络信息/Pasted%20image%2020260918184148.png`，不删） |

### 不在本次范围

- 不合并、拆分或改名任何笔记，不移动文件或目录，不清理空目录。
- 不补 `status` / `source_project`，不更新正文技术结论、不新增内容性论述。
- 不改动 `linux/SMB挂载/`、Debian 教程及其他未列入 52 篇的文件。
- 不改 `linux/用命令文件下载（Linux-macOS）.md:864` 的既有表格错误、`linux/sortspec.md` 空正文等范围外问题，仅在报告列出。
- 不提交、不推送，不改全局配置。

## 验证与交付

1. `npm run note:check -- <草稿> --report check-reports/<文件名>.txt`：52 篇均需 0 error；已有警告（代码块语言未标注、跨目录链接在草稿路径下的静态提示）复核后保留。
2. `npm run note:publish -- <草稿> --to <目标> --baseline <original> --vault "/Users/zhqznc/Documents/项目"` 只读预览；`Ubuntu Server SSH 配置指南.md` 因既有未解析双链 `SCP` / `SFTP` / `密钥认证` 需加 `--allow-missing` 并逐项展示警告。
3. 向用户集中展示目标、差异、警告、覆盖清单、删除清单并取得明确授权后，按单文件“预览 → 立刻用本次预览码发布”的顺序写回（多文件互链会使先前预览码失效）；同步通过 Obsidian trash 删除 5 项。
4. 写回后核对成稿、`.study-backups/<原文码>.md` 备份与 Obsidian 链接/未解析结果，填写 `update_report.md`。
