# MOC 同步报告

- 运行：`cdn-site-basics`（P7）
- Vault：`/Users/zhqznc/Documents/项目`
- MOC：`网络与部署/网络与部署 MOC.md`
- 工作区草稿：`workspace/cdn-site-basics/output/moc_draft.md`
- 授权依据：用户在 P0 选择 3.B，确认发布 `网络与部署/CDN 站点入门.md` 并更新 `网络与部署/网络与部署 MOC.md`；P7 正式预览与此前展示的差异一致。
- 预览审阅码：`ab156d301c57ffd6f76f1fae481be2030bac48238d09c5b2b306ffe59267280a`
- 覆盖项：覆盖 `网络与部署/网络与部署 MOC.md` 原文，原文码 `0eff342d6427387df9affdc918eab13f77cbc43563fa5980e361c410b15a8007`；原文备份在 `workspace/cdn-site-basics/output/.study-backups/0eff342d6427387df9affdc918eab13f77cbc43563fa5980e361c410b15a8007.md`。
- 新增分组：`## CDN`
- 新增索引：
  - [[CDN 站点入门]] - CDN 概念入门：CDN 站点是什么、一次请求怎么走、有什么用与代价，零基础友好。 #CDN #网络
- 变更范围：仅在 `## 域名与 DNS` 与 `## Inbox` 之间插入 `## CDN` 分组和上述 1 条索引；原文其他内容未改动。
- 回执：`workspace/cdn-site-basics/output/moc-publication.json`（review 与上述审阅码一致，target 为 MOC 实际路径，original 为原文码，outputHash 与实际文件一致）。
- 核对结果：
  - `cmp` 确认实际 MOC 与 `moc_draft.md` 一致。
  - Obsidian 解析 `网络与部署 MOC.md` 的出链为 4 条，分别指向 `域名完全上手`、`域名概念入门`、`CDN 站点入门`、`腾讯云子用户 API 密钥实战`，全部可解析到库内文件。
  - `CDN 站点入门.md` 的入链包含 `网络与部署/网络与部署 MOC.md`。
  - MOC 只保留分组、双链和一句话说明，未复制正文；`moc_draft` 静态检查为 0 错误、4 条跨目录双链 warning（目标均已在库中确认存在）。
