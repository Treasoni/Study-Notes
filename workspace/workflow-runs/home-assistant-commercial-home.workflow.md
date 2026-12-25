---
workflow_id: learning-note-flow
workflow_name: 学习笔记工作流
workflow_version: 2
review_contract: 1
delivery_contract: 1
state_file_type: workflow-run
run_id: "home-assistant-commercial-home"
task: "基于 Home Assistant 的商业化智能家居产品可行性评估（许可证、套壳与 3D 可视化）"
created_from: ".ai/workflows/learning-note-flow/state-template.md"
topic: "基于 Home Assistant 的商业化智能家居产品可行性评估（许可证、套壳与 3D 可视化）"
project_slug: "home-assistant-commercial-home"
created_at: "2026-12-25"
last_updated: "2026-12-25"
current_phase: done
current_status: complete
mode: outline
learning_review: true
review_mode: auto
auto_reviewed_phases: "P0,P1,P2,P3,P4,P5,P6"
confirmed_phases: ""
skippable_phases: "P7"
mode_dependent_skips: "P3,P4"
allowed_modes: "outline,freeform"
mode_change_phase: "P2"
blocked_reason: ""
reviewed_snapshot: "3393f6698c04e7cc99f16cadc5571c6270dfb3b7a19f6836ac238c660956a218"
approved_sample: "7b054cddf47aca3b0c15f5b624f93ca03808f20ab921c9834eff3e0fb2048e48"
approved_outline: "23aeaf1482f5409d9fa89e77e47e21395061a761bebdabeed2c5d3ff1606bd44"
approved_chapters: "{\"01_先给结论——这个想法可行吗.md\":\"7355a3ebc2ce1d2485552fd36a66e8cad3197b3cd57fb14bf9a3e1a3ceda090a\",\"02_第一问——能不能商用.md\":\"dbd89d905e0f6bb4b83d968da1b9293c5f6e9aa1e170e9dd45763ef4b10526a5\",\"03_第二问——套壳与更新控制.md\":\"f31789ef54dad919dda1f1da0391eb53c42c15a33f9fc3be71cd19bbd5cf5668\",\"04_第三问——3D 可视化怎么选.md\":\"ab9503b8c92573c71ad8e4818296f0573f6970468d2e428dd2386810702ced63\",\"05_综合判断——MVP 与合规清单.md\":\"80ac19c1b99a7b68d2cb4d98bf42e7c1ecaaca9a09408fd3404a9f61102278f1\",\"06_常见误区与延伸问题.md\":\"4debac52d492ec5b219f642952f3165fe7692780d8a40d3011c75645c26dbe8a\"}"
approved_publication: "workspace-only"
published_draft: "0ecd7360cf62a33de02effaa9365629a326c30c53e06164324f33eb1bc2c7724"
---

# 学习笔记工作流 - 执行检查清单

> 工作流：learning-note-flow
> 主题：基于 Home Assistant 的商业化智能家居产品可行性评估（许可证、套壳与 3D 可视化）
> 运行标识：home-assistant-commercial-home
> 项目标识：home-assistant-commercial-home
> 创建时间：2026-12-25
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
| P6 | 工作区交付：成稿已补 frontmatter/标签/关联阅读，note:check 0 错误（2 条跨目录双链警告，发布时核对），P6 --draft 通过；用户未指定发布位置。 (workspace-only) | 2026-12-25 22:28 |
| P5 | final_note 按 6 章顺序组装、脚注统一归集且 ID 唯一；learning_review 含核心问题回顾与知识缺口、验收项逐条映射、自测与未执行的验证实验标注如实；正文汉字约 6050，符合 5000–7000 篇幅。 | 2026-12-25 22:27 |
| P4 | 6 章逐章核对：章题与大纲一致、字数合计汉字约 6050；每章含结论先行、类比与来源脚注；核对官方原文引文、品牌政策、小米许可、HA Bridge 与 3D 许可证表述与 P2 素材一致。 | 2026-12-25 22:27 |
| P3 | 大纲 6 章、每章含篇幅/要点/来源/代码标记；与 P0 六项验收目标逐项对应；样稿 335 个非空白字符，覆盖 Apache 2.0 义务、品牌限制与第三方许可反例；overlap_outline 已记录继续新建。 | 2026-12-25 22:26 |
| P2 | 三线来源已核对原文：Apache 2.0 §2/§4/§6/§7、官方品牌政策、小米非商业许可、REST/WebSocket/Ingress/自定义面板、HA 发布节奏、HA Bridge 文档、smzdm 社区报道、Selora Homes 发布稿、9 个 3D 开源仓库；结论、覆盖缺口与写作交接齐全。 | 2026-12-25 22:25 |
| P1 | 候选来源覆盖三条线，已去重；自动模式选定三线并行并记录理由与缺口 | 2026-12-25 22:22 |
| P0 | 已核对核心问题、已有基础、重点深度、排除内容、期望篇幅与可验证验收要求；首次查重为 CREATE 新建并记录理由 | 2026-12-25 22:20 |

## 用户确认记录

| 阶段 | 确认内容 | 时间 |
|------|----------|------|
| | | |

---

## 跳过记录

| 阶段 | 确认内容 | 原因 | 时间 |
|------|----------|------|------|
| P7 | 按自动模式跳过 | 用户未指定 MOC 路径，按约定只保留工作区成稿 | 2026-12-25 22:28 |
| | | | |

---

## 异常记录

| 时间 | 阶段 | 问题描述 | 处理方式 |
|------|------|---------|---------|
| 2026-12-25 22:28 | P7 | 跳过阶段：用户未指定 MOC 路径，按约定只保留工作区成稿 | 继续推进到下一未完成阶段 |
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
