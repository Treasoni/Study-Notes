---
workflow_id: learning-note-flow
workflow_name: 学习笔记工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "tencent-cloud-subuser-api-key"
task: "腾讯云 API 密钥管理：使用子用户 API 密钥代替主账号 API 密钥"
created_from: ".ai/workflows/learning-note-flow/state-template.md"
topic: "腾讯云 API 密钥管理：使用子用户 API 密钥代替主账号 API 密钥"
project_slug: "tencent-cloud-subuser-api-key"
created_at: "2026-12-26"
last_updated: "2026-12-26"
current_phase: done
current_status: complete
mode: outline
learning_review: true
review_mode: auto
auto_reviewed_phases: "P0,P1,P2,P3,P4,P5"
confirmed_phases: "P6"
skippable_phases: "P7"
mode_dependent_skips: "P3,P4"
allowed_modes: "outline,freeform"
mode_change_phase: "P2"
blocked_reason: ""
reviewed_snapshot: "33851b339388d0b52a4cc0bae4a4b53f055a806daaea59afc3b6d2e214b6f41e"
approved_sample: "cdb9b1c8490796925a6a96eba600a224a2c9e1217a4939a0b09902b911a0e5bc"
approved_outline: "81d910c2d2f346d73f1557c6556e9a0b3840f1b6c05cded17e9a879c1d04a696"
approved_chapters: "{\"01_为什么不用主账号密钥.md\":\"6361db22a27aff0a1474a806d6f34fc8181307779b18532ea079986c8ee5e5a1\",\"02_新建子用户并设置编程访问.md\":\"13d31eed33b94dd0d9439cf33acd9d6cb5a5672fdb8f173496100aa48bca14a8\",\"03_只给子用户 DNSPod 权限.md\":\"8a3e39c6c88572b5dd422b8fbef0c8da850fca681c1ca7ddc17565df85721c5a\",\"04_创建子用户 API 密钥.md\":\"fcfdf8a37463b01538388c1c1817563378cb6e8171092a956debeaac7983ae4a\",\"05_填进 1Panel DNS 账户并验证.md\":\"900766877ac511f465c90a1634ab8813743c8cc471bb4bbeccd1dca09eccf25a\",\"06_轮换、停用与泄露处置.md\":\"2a00262a4bd76fe6821c8ede7134910d8f8feb16a0152145a1df16f1551d21d7\"}"
confirmed_snapshot: "4ff4ddf8868cb9b81a4bfb748a5354b59f9b907904464c76c1f9ebf089f661f1"
approved_publication: "eb5775aa5e83e6d6e4c80296fd1d91161e4e32266f60496634867be857103328"
published_draft: "89b39344417607f7aa68994ad27aa1b31b0b8e6568f55155a001a43883c0971e"
---

# 学习笔记工作流 - 执行检查清单

> 工作流：learning-note-flow
> 主题：腾讯云 API 密钥管理：使用子用户 API 密钥代替主账号 API 密钥
> 运行标识：tencent-cloud-subuser-api-key
> 项目标识：tencent-cloud-subuser-api-key
> 创建时间：2026-12-26
> 当前阶段：完成
> 状态图例：⬜ 未开始 | 🔲 进行中 | ✅ 已完成 | ⏭️ 跳过

---

遵循 `.ai/guides/note-quality.md` 的审阅方式。新运行默认 auto，开头集中明确目标和范围，随后逐项自检、review、complete，连续推进。manual、迁移及无 review_mode 的旧运行逐阶段等待用户确认后 confirm、complete。外发或覆盖须取得实际授权，自动模式集中展示差异。

## 阶段 0：意图澄清
- [ ] 用户输入已分析
- [ ] 核心问题、已有基础、重点深度、排除内容、期望篇幅与验收要求已确认，首次查重保存到 `overlap_intent.md`
- [ ] 笔记类型已确定（实战/概念/心得/对比）
- [ ] 学习深度已确定（入门/上手/精通）
- [ ] 用户基础已确定（零基础/有了解/熟悉）
- [ ] 输出位置策略已确定（项目 output / 用户指定 Obsidian vault）
- [ ] 如发布到 Obsidian，vault_path、note_folder、moc_path 已确认或标记待补
- [ ] 意图文件已生成：`./00_intent.md`

> [P0] ✅ 已完成

---

## 阶段 1：探测式收集
- [ ] 按用户目标选取探测方向，获准委派时可并行，否则由当前 Agent 执行
- [ ] 探测结果已汇总
- [ ] 方向菜单已生成，逐步模式已展示
- [ ] 学习方向已选定并说明理由
- [ ] 探测结果已保存：`./01_explore_result.md`

> [P1] ✅ 已完成

---

## 阶段 2：深度收集
- [ ] 已根据用户选择的方向启动深度收集
- [ ] 对照核心问题和学习基础筛选资料，按需保留推导、案例和常见误区
- [ ] 每个重点有对应来源和锚点，标明证据缺口与冲突
- [ ] 随性模式须复核 `overlap_outline.md` 和 `writing_sample.md` 并确认后才能完成 P2
- [ ] 素材质量已确认（官方文档数、教程数、深度文章数）
- [ ] 深度素材已保存：`./02_deep_research.md`

> [P2] ✅ 已完成

---

## 阶段 3：大纲生成（大纲模式）
- [ ] 已读取意图文件和深度素材
- [ ] 已根据笔记类型选择大纲结构
- [ ] 大纲已生成（≤3级层级）
- [ ] 每章已标注：篇幅、素材引用、代码示例
- [ ] 大纲、`overlap_outline.md`、300–500 字 `writing_sample.md` 已按模式审阅
- [ ] 大纲已保存：`./03_outline.md`

> [P3] ✅ 已完成

---

## 阶段 4：逐章写作
- [ ] 按大纲逐章核对连贯性、样稿深度和证据，自动记录到 `chapters/reviewed.md`，逐步模式由用户批准后记入 `chapters/confirmed.md`

**进度**：见本模式的章节清单，总数来自已确认的大纲。

> [P4] ✅ 已完成

---

## 阶段 5：收尾组装
- [ ] 已核对章节清单或随性模式的资料与样稿
- [ ] 组装方式已确认（A: 按顺序拼接 / B: 重新排序 / C: 保持零散）
- [ ] 按需添加过渡语
- [ ] 按需生成目录
- [ ] 标题层级已统一
- [ ] 引用已检查
- [ ] 完整笔记已保存：`./output/final_note.md`

- [ ] 单独保存 `output/learning_review.md` 并请用户核对核心问题与知识缺口

> [P5] ✅ 已完成

---

## 阶段 6：Obsidian 美化与发布
- [ ] 已读取 Obsidian 输出规则
- [ ] 最终保存位置已确定（vault_path + note_folder，或仅项目 output）
- [ ] frontmatter、标签、Callout、双链已按 Obsidian 规则处理
- [ ] 工作区草稿已通过 note:check。按 `.ai/guides/obsidian/note-system.md` 确认审阅码并用 `--state` 发布、核对回执，或记录 `workspace-only`

> [P6] ✅ 已完成

---

## 阶段 7：MOC 同步
- [ ] 已定位 MOC 并在工作区准备 `output/moc_draft.md`，新交付协议按发布规范带 `--state` 和 `--moc` 确认写入，核验独立回执
- [ ] 新笔记双链已加入 MOC
- [ ] 已去重并更新摘要/标签
- [ ] MOC 只保留索引，不复制正文，核对结果写入 `output/moc-report.md`

> [P7] ⏭️ 跳过

---

## 自动审阅记录

| 阶段 | 复核依据 | 时间 |
|------|----------|------|
| P5 | 组装方式 A（按 chapters/reviewed.md 顺序拼接）；output/final_note.md 为 H1 标题 + 目录 + 六章（第一章…第六章，H2/H3 层级统一），脚注 c1-1…c6-3 无重复、引用与定义逐章配对（6/6、3/3、5/5、3/3、5/5、3/3）；note:check 0 错误、3 条跨目录双链 warning（发布到 vault 后成立）；workflow:check P5 通过；output/learning_review.md 含核心问题回顾（Q1–Q6 与 4 条验收要求映射、深度与篇幅对照）、知识缺口、理解自测、实战验证（未执行，只给预期观察）、知识关联；正文中文约 3754 字 + 英文词 349（混合口径约 4100，中文计字在 2500–4000 内） | 2026-12-26 15:03 |
| P4 | P4 六章按大纲顺序完成并逐章核对：01 为什么不用主账号密钥（含主账号/子用户对照表，Q1）、02 新建子用户（控制台四步+访问方式以面板为准，Q2）、03 只给 DNSPod 权限（两条授权路径+预设策略+4 接口最小策略 JSON 逐段解释，Q3）、04 创建子用户 API 密钥（入口/SecretKey 只显示一次/限制，Q4）、05 1Panel DNS 账户填写与排错表+回链 05 笔记 5.6（Q5）、06 轮换与泄露处置（Q6）；正文字数约 4100（中文字 3713），脚注 25 条均带定义且章节前缀唯一；note:check 0 错误，仅 3 处跨目录双链 warning（目标在 vault 中存在）；写作符合入门优先与样稿深度 | 2026-12-26 15:02 |
| P3 | P3 审阅：03_outline.md 为实战笔记 6 章（约 3400 字，≤3 级），逐章标注篇幅/覆盖要点/素材引用/代码示例（仅第三章有策略 JSON），覆盖 P0 六个核心问题与四项验收，排除项未出现；二次查重 overlap_outline.md 命中 05_https-reverse-proxy.md 5.6:188/5.7 等，唯一实质重合仍是 5.6 那句 DNS 账号建议，维持 CREATE 新建 + LINK 回 05；writing_sample.md 490 个非空白字符（300–500），结论先行、比喻先于术语、术语首次出现即解释，符合入门优先契约 | 2026-12-26 15:00 |
| P2 | P2 深度素材完成：15 条一手来源（官方文档 13 + 1Panel/lego 源码 2）与 1 条本地来源，逐条对应 6 个核心问题；更正 P1 的 API 粒度 URL 为 598/99243 并核实 DNSPod 资源级粒度与 4 个接口；核实 1Panel v2.6.1→lego v5 腾讯云 provider 只调 DescribeDomainList/DescribeRecordList/CreateRecord/DeleteRecord；覆盖缺口与推导项已列明 | 2026-12-26 14:59 |
| P1 | 已按三个视角整理 16 条候选并去重，选定 CAM 子用户→DNSPod 权限→子用户密钥→1Panel DNS 账户主线 | 2026-12-26 14:54 |
| P0 | 意图覆盖核心问题、已有基础、重点深度、排除项、篇幅与验收要求；首次查重完成，选择 CREATE 新建并 LINK 回 05 笔记 | 2026-12-26 14:53 |

## 用户确认记录

| 阶段 | 确认内容 | 时间 |
|------|----------|------|
| P6 | 用户确认草稿与目标（写回）：新建 网络与部署/域名完全上手/腾讯云子用户 API 密钥实战.md；已展示 frontmatter、目录与 6 章内容，同意写入 (eb5775aa5e83e6d6e4c80296fd1d91161e4e32266f60496634867be857103328) | 2026-12-26 15:09 |
| | | |

---

## 跳过记录

| 阶段 | 确认内容 | 原因 | 时间 |
|------|----------|------|------|
| P7 | 按自动模式跳过 | 用户未要求同步 MOC，沿用默认决定不同步；新笔记已在自身导航链接 域名完全上手 与 HTTPS 与反向代理 5.6，未写入任何 MOC 文件 | 2026-12-26 15:10 |
| | | | |

---

## 异常记录

| 时间 | 阶段 | 问题描述 | 处理方式 |
|------|------|---------|---------|
| 2026-12-26 15:10 | P7 | 跳过阶段：用户未要求同步 MOC，沿用默认决定不同步；新笔记已在自身导航链接 域名完全上手 与 HTTPS 与反向代理 5.6，未写入任何 MOC 文件 | 继续推进到下一未完成阶段 |
| | | | |

---

## 方向调整记录

| 时间 | 原方向 | 新方向 | 是否需要补充收集 |
|------|--------|--------|-----------------|
| | | | |

---

## 最终产出

- **笔记类型**：
- **总字数**：
- **章节数**：
- **输出格式**：
- **文件路径**：
- **Obsidian Vault**：
- **MOC 路径**：
