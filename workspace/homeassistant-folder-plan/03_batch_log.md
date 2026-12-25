# Home Assistant 整合批次记录

## 2026-12-25 · 试做组 8e7b7845a3d6677d

- 已自动复核。把「三种部署方式全景」「核心对比表」「选型决策树与建议」融合进部署主篇首节，改成一张对比表、一条三步选型路径和一段 Supervised 迁移提示。原 HAOS 安装、Compose 示例、首次登录验收和迁移段落未改。
- 草稿：consolidation/8e7b7845a3d6677d/merge_draft.md
- 差异：[仅与主篇对照](consolidation/8e7b7845a3d6677d/main.diff)；[完整四来源差异](consolidation/8e7b7845a3d6677d/changes.diff)。
- 来源与待复核项：[来源映射](consolidation/8e7b7845a3d6677d/sources.json)含三个拟归档来源、24 个旧标题候选映射。没有块 ID 和附件迁移；四个参与原文的字节摘要均未变化。旧资料中的固定资源数值、自动更新周期、旧采用率未当成当前承诺。没有另做版本核验。
- [静态检查](consolidation/8e7b7845a3d6677d/note-check.md)无错误，两处跨目录链接警告均为保留的安装专题；目标在 `homeassistant/` 各唯一。未做 Obsidian 实际渲染或全库查链。
- 在小范围检索中，旧章节仍被本专题的 HAOS 虚拟机、Supervised、迁移章节导航引用。尚未修复。正式写回前需按授权核对正文、导航、标题/块等引用，存在找不到等价段落的链接就先保留旧稿。
- 本轮只交试做草稿，P3 保持进行中；等确认样稿风格后继续后续组。不覆盖原文、不修改 MOC、不归档。

## 2026-12-25 · 安装批次 b49e49e6b2a7ec25 / 69cc591ad4c6dfbb

- 用户认可试做方向后继续工作区整合；未取得正式写回、全库查链或归档授权。
- 草稿：consolidation/b49e49e6b2a7ec25/merge_draft.md
- HAOS：实体机写盘与 UEFI、虚拟磁盘导入、Proxmox/VMware/群晖等平台差异、USB 直通与首次登录。不同总线和 EFI 设置按案例保留差异，不强制一套参数。
- 草稿：consolidation/69cc591ad4c6dfbb/merge_draft.md
- Container：保留一份最小 Compose，补上原配置复用、/config 与隐藏数据、启动检查、局域网发现及设备权限边界。旧参数、镜像地址与「只换标签就能回滚」不当作通用操作。
- 两组合计 10 份原文逐篇核对并以工作区补充节自动复核；与试做组一起核对 14 份来源字节未改。补充节本轮不指定正式归档。原有迁移小节和两个安装专题入口保留，分别等后续迁移和运维整合完成后复核。
- 连读：[部署主篇整合预览](previews/Home%20Assistant%20部署选型与首次安装（整合预览）.md) · [对比试做稿的差异](previews/部署主篇-安装批次.diff) · [预览检查](previews/部署预览检查.md)。静态检查无错误；两处跨目录链接警告为已知保留专题链接。Compose YAML 解析通过，未实机部署。P3 仍在进行。
