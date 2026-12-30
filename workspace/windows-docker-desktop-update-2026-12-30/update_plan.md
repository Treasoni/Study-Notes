# 更新计划 — Windows Docker Desktop 安装指南（国内网络版）

- 项目目录：`workspace/windows-docker-desktop-update-2026-12-30/`
- 目标文件：`docker/Windows-DockerDesktop安装指南-国内网络版.md`
- 模式：`integrate`（单篇更新，全面核查、局部替换过时内容；不创建命名运行）
- 审阅方式：`auto`（任务未指定，个人偏好为空，按默认；正式写入前仍需用户授权）
- 交付方式：`patch-in-place`（原文件明确，预览差异后取得覆盖授权再写回原路径）
- 日期：2026-12-30

## 用户要求

“更新我这里的笔记，把旧的部分替换” → 以 2026-12-30 为基准，通读全文，按官方文档与实测结果替换已失效、已过时的说法，保留仍然有效的内容、整体结构和个人内容。

## 修改边界

- 允许：系统要求表、安装步骤与安装器界面说明、下载章节链接、镜像源列表与配置示例、WSL 相关命令与链接、排查流程中过时的措辞、参考资料与更新记录。
- 不做：不改变全文结构和小白友好的写法；不删除仍有效的内容；不重写个人笔记；不调整排版/美化；不改动非本笔记的其他文件。
- 保护：保留 `created: 2026-03-29`；`updated` 改为 2026-12-30；保留个人笔记 callout；保留每条已有效的外部链接与既有更新记录；保留章节标题和锚点（快速导航、内部双链依赖）。

## 改写依据

- `.ai/skills/note-updater/SKILL.md`：`integrate` 规则（逐项核实、原位置替换、保留历史、独立报告）。
- `.ai/guides/obsidian/note-style.md`：入门优先契约，保持原有比喻和讲解方式，不降级深度。
- `.ai/guides/obsidian/note-system.md`：格式化与原文保护。
- 核实来源与逐项结论见 `stale_map.md`。

## 关键核实结论

1. 官方系统要求已变化：Windows 10 22H2 (19045) / Windows 11 23H2 (22631)+、8GB 内存、WSL 2.1.5+、LanmanServer 服务；Windows 10 已于 2025-10-14 结束支持。
2. 4.97+ 安装器默认 per-user 安装，Configuration 页改为选择后端；安装后不会自动启动。
3. `github.com/docker/docker-desktop/releases` 实测 404；官方改用 `/desktop/setup/install/windows-install/` 与 `/desktop/release-notes/`。
4. 镜像源 2026-12-30 实测：1ms / xuanyuan / daocloud / free.hubfast.cn / dockerproxy.link 在线；1panel.live、nju 返回 403；ustc、163、jiaxin、dockerproxy.net 无法连接。
