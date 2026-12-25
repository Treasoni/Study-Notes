# Home Assistant 整合交付与正式写回预览

**工作区整合已完成；正式目录未写回。** 64 篇原文及原地的 1 张截图保持不动。计划将常用阅读收拢为下列 4 篇主笔记和 1 个目录，59 篇旧内容拟移出库而不永久删除。归档中的历史脚本、站点记录和长案例仍可追溯。

| 工作区成稿 | 原位差异 | 内容 |
| --- | --- | --- |
| [[workspace/homeassistant-folder-plan/previews/final/01 部署选型与首次安装.md\|部署选型与首次安装]] | [[workspace/homeassistant-folder-plan/previews/final/01 部署选型与首次安装.diff\|差异]] | 选型、HAOS 实体机/虚拟机、Container、首次验收、迁移矩阵 |
| [[workspace/homeassistant-folder-plan/previews/final/02 日常运维与排障速查.md\|日常运维与排障速查]] | [[workspace/homeassistant-folder-plan/previews/final/02 日常运维与排障速查.diff\|差异]] | 命令速查、恢复演练、原故障截图、HACS、伴生服务 |
| [[workspace/homeassistant-folder-plan/previews/final/03 自定义集成开发.md\|自定义集成开发]] | [[workspace/homeassistant-folder-plan/previews/final/03 自定义集成开发.diff\|差异]] | 一个传感器串起配置流、共享刷新、实体、分发 |
| [[workspace/homeassistant-folder-plan/previews/final/04 跨品牌自动化与 AI 实践.md\|跨品牌自动化与 AI 实践]] | [[workspace/homeassistant-folder-plan/previews/final/04 跨品牌自动化与 AI 实践.diff\|差异]] | 交付顺序、设备接入、自动化例子、FastAPI + DeepSeek 对照和降级 |
| [[workspace/homeassistant-folder-plan/previews/final/Home Assistant MOC.md\|Home Assistant MOC]] | [[workspace/homeassistant-folder-plan/previews/final/Home Assistant MOC.diff\|差异]] | 四个入口，客户项目与 Inbox 保留 |

## 复核和预览

- 16 组全部自动复核，64 个原文摘要逐篇一致；静态检查 5 稿均无错误。跨目录静态警告单独核对实际文件，运维篇使用原图、路径未变。没有部署实测、设备实测或 Obsidian 真实渲染。
- [[workspace/homeassistant-folder-plan/previews/final/拟归档清单.md|59 篇逐文件去向]]和五个正式目标的差异均已列出；附件不在归档清单。首批官方工具预览确定了拟用库外目录 `/Users/zhqznc/Documents/Study-Notes-archive-9da6d69a25103014ab55/`，没有创建，也不是全量应用凭证。
- 全范围严格链接预览未通过：原 MOC 的 `customers/客户A/客户A MOC` 原本就无法解析。按原计划保持这个客户入口不动，没有猜测替代路径或删链。
- 排除该既有缺失项的只读诊断识别出 3 条受归档影响的引用：2 条位于原 MOC，在 MOC 草稿中改为四主篇入口；1 条来自 Hermes 实践笔记，[[workspace/homeassistant-folder-plan/previews/final/拟修复-目录外入链.md|拟转向主稿中专门的 FastAPI + DeepSeek 案例]]，未改范围外正文。可见 Markdown、Canvas/Bases 的相关引用已由诊断检查，隐藏及插件动态查询不在检查范围。
- 当前 Obsidian CLI 无法连接运行中的 Obsidian，正式移动无法做链接感知验证。正式覆盖、改链和库外归档在展示本次确切预览后才可授权；本轮不执行写回。

## 过时项（只标记，未作新版本巡检）

- 旧 Supervised、独立 Python Core、社区 HAOS-CN 及旧镜像代理只作历史背景；不沿用旧 PVE EFI 盘/控制器通则、固定下载量与时间、硬编码 DNS、全特权模板。
- 保留 Apps 与原 Add-ons 的称谓边界；CLI 的实际子命令按实例核对。不要把旧 HACS 下载地址和授权方式混用，或把 Docker Hub 的代理当作 GHCR 代理。
- 老设备支持率、固定的 AI 版本名、成本和延迟不转成现行承诺。部署、恢复、硬件、模型仍需按实际现场验证。
