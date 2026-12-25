# 笔记重合检查

首次上线 静态个人博客 Astro Fuwari 构建 dist Caddy 静态文件 SSH SCP 上传 DNS A记录 腾讯云 ICP备案 HTTPS 证书 发布目录 更新 回滚 排错

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/workspace/deeptutor/output/final_note.md:832 · 5.5 EduHub 技能生态：Agent-Skills 格式、搜索/安装/发布、安全门
匹配词：上传、发布、回滚、文件、次上、目录、静态

> **版本与代理发布**：版本按 semver 并存，安装用 `@version` 钉版，默认取 latest；rollback 把 latest 指针移到旧版本（不新建版本）[S12]。一旦 slug 存在，只有所有者（或 admin）能发新版或回滚；每次上传还会过静态扫描（可疑模式如 pipe-to-shell、env 外泄、原生可执行文件会被标记）[S12]。想让 Codex / Claude Code 代发技能，可以走"给 agent 在线指南 + `--dry-run` 前置验证"的流程，先 dry-run

