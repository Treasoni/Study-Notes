# Linux 笔记轻量整理报告

- 完成日期：2026-12-27 20:57 CST
- 模式：`note-updater` / `reorganize`（轻量整理，原位修改，不合并、不移动、不改文件名）
- 用户授权：用户在集中预览后回复「1」，授权 52 篇原位写入与覆盖，并授权通过 Obsidian 回收站删除 5 项清理目标。
- 工作区：`workspace/linux-light-organize/`
- 原文保护：`workspace/linux-light-organize/original/<相对路径>` 保留 52 份 byte-exact 原件；发布时全部带 `--baseline`，且每次覆盖均在 `updated/<所在目录>/.study-backups/<replace 原文码>.md` 生成 52 份校验原件备份。
- 发布回执：`workspace/linux-light-organize/publish-log.json` 记录 52 个目标的 `confirm`（审阅码）与 `replace`（原文码）；`workspace/linux-light-organize/publish-receipts/` 保存逐文件预览与发布输出。

## 实际交付

### 写入（52 篇，全部原位覆盖）

- Frontmatter 补全 9 篇：`linux/Linux换源.md`、`linux/Ubuntu Server SSH 配置指南.md`、`linux/Ubuntu curl SSL连接问题排查.md`、`linux/WSL-Windows子系统forLinux.md`、`linux/cpu的线程和内核.md`、`linux/linux的LVM管理.md`、`linux/linux的文件权限.md`、`linux/linux磁盘相关的知识.md`、`linux/linux系统安装教程/Ubuntu Server 安装教程.md`
- MOC 与索引 3 篇：`linux/linux MOC.md`、`linux/linux常用命令/Linux 常用命令速查索引.md`、`linux/Linux网络信息获取与概念/_index.md`
- 常用命令章节前后篇导航 14 篇、网络信息章节前后篇导航 11 篇（顶部与底部各一条，共 50 条导航）
- GitHub 系列 8 篇、Ubuntu 代理与 Docker 系列 7 篇：保留既有导航，完成 wikilink 全路径归一化

共修复/归一化 31 篇中的链接，核心包括：

- 裸 `[[README]]` 统一指向各系列 `README`，不再误连 Vault 根 `README.md`
- MOC 的 `../00-索引/MOC` 修正为 `知识库总索引 MOC`
- MOC 表格内 `[[...]]` 的 `|` 转义与「最近更新」表重写（19 → 29 条，按 frontmatter `updated` 降序；`updated` 改为 2026-12-27）
- `Linux 常用命令速查索引` 新增下载笔记入口并更新学习顺序
- `Linux 文件内容查看与搜索.md:166` 修复表格行内代码裸 `|`
- `Ubuntu curl SSL连接问题排查.md` 修复 `##` 锚点

### 删除（5 项，均为 Obsidian 回收站操作）

- `linux/update_plan.md`
- `linux/assets/linux磁盘相关的知识/file-20260202185424052.png`
- `linux/assets/linux磁盘相关的知识/file-20260202185441540.png`
- `linux/assets/linux磁盘相关的知识/file-20260202185455396.png`
- `linux/assets/linux如何修改网络信息/file-20260204122916989.png`

## 核对结果

- 52 篇正式文件与 `updated/` 草稿逐字节一致（SHA-256 比对通过）。
- 5 个删除项在正式库中均已不存在；Obsidian CLI 均返回 `Moved to trash`。
- 52 份 `original/` 与整理前正式文件逐字节一致；52 份 `.study-backups/<replace>.md` 均存在。
- `npm run note:check` 复查 52 篇正式文件：**0 error**。632 条 warning 为既有风格提示（跨目录链接在单文件静态检查中的提示、代码块未标注语言等），不阻断发布。
- Obsidian `links` 核对：MOC、GitHub/Ubuntu 系列链接、章节前后导航均解析到预期目标；`unresolved verbose` 中 `linux/` 实际笔记仅剩既有 `Ubuntu Server SSH 配置指南.md` 的 `SCP`、`SFTP`、`密钥认证` 与 `Debian安装教程.md` 的既有概念链接（后者不在本次修改范围）。
- `git status` 中 `linux/` 范围为 52 个 `M` 与 5 个 `D`，无其他文件被本次操作修改；先前已有的工作区改动保持不变。未提交、未推送。

## 未覆盖项与提示

- 未修改任何正文技术内容、参数、命令或结论；未合并/拆分/移动/改名任何笔记。
- 未给仍缺 `status` / `source_project` 的笔记补造字段。
- `linux/用命令文件下载（Linux-macOS）.md:864` 的既有表格裸 `|` 问题、`linux/sortspec.md` 空正文、Debian 教程既有未解析概念链接、既有代码块语言未标注均不在本次范围。
- 未清理空目录（规则要求仅在用户明确提出时处理）。
- 整理材料的脚本 `build_drafts.py`、`publish_all.py` 保留在工作区备查。

## 通读与复核

- 草稿按 `update_plan.md` 与 `stale_map.md` 逐类复核：仅执行 frontmatter、链接、导航、MOC/索引与两处格式小修复，无越界内容改写。
- 完整差异见 `workspace/linux-light-organize/previews/ALL_DIFFS.md`；集中摘要见 `previews/SUMMARY.md`。
