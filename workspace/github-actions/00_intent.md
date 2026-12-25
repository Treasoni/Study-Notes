# GitHub Actions - 意图文件

## 基本信息

- **主题**: GitHub Actions
- **项目标识**: github-actions
- **创建时间**: 2026-12-25
- **当前阶段**: 阶段 0
- **输出目标**: project-output（仅写入工作区）
- **Vault 路径**: 待指定（用户未指定发布位置，默认只留工作区）
- **笔记目录**: 待指定
- **MOC 路径**: 不适用（用户未要求同步 MOC）
- **审阅方式**: auto（默认）

## 核心问题

1. GitHub Actions 是什么？它和 GitHub 平台是什么关系？
2. 它能干什么？有哪些典型用途（CI 测试、构建打包、自动部署、定时任务、Issue/PR 自动化等）？
3. 它由哪些核心概念组成（workflow、event/trigger、job、step、runner、action、secret 等），彼此如何配合？
4. 一个最小可运行的 workflow 长什么样？`.github/workflows/*.yml` 文件是什么样子、放在哪里、如何被触发？
5. 免费额度、使用场景边界和常见误区有哪些？什么情况下不适合用它？

## 已有基础

零基础（默认假设）：了解 Git 与 GitHub 的基本操作（仓库、提交、PR），未接触过 CI/CD 与 GitHub Actions。前置知识在正文中即用即讲，不默认读者熟悉 YAML 或持续集成概念。

## 重点深度

- **是什么 / 解决什么问题**：深入，要讲清「事件触发 + 在云端机器上跑任务」的定位，并配具体产物和例子。
- **能干什么（典型用途）**：深入，按场景分类，每类给出可代入的具体例子。
- **核心概念与配合方式**：适中，用一张从触发到运行的关系图/表格说清 workflow → job → step → action/runner，并给名词扫盲表。
- **最小 YAML 示例**：适中，给完整 `.github/workflows/ci.yml` 文件 + 逐段解释，标注新手可跳过。
- **价格/额度与限制**：简述，点到为止（公开仓库免费、私有仓库分钟数、常见限制）。
- **自定义 Action 开发 / 高级运维**：简述或不展开，仅在概念上提及。

## 排除内容

- 编写并发布自定义 Action 的完整教程（Docker Action、Composite Action 深入）
- GitHub Enterprise 专属功能与企业管理策略
- GitHub API / GraphQL 编程与 Actions 的高级安全加固细节
- 与其他 CI 工具（GitLab CI、Jenkins）的详细逐项对比

## 期望篇幅

约 4000–6000 字，概念笔记篇幅；入门优先写法，比喻 + 术语 + 具体例子 + 对比表，代码示例独立成节并标注可跳过。

## 验收要求

读完后能独立做到：

1. 用一两句话向别人解释 GitHub Actions 是什么、解决什么问题。
2. 说出至少 5 类典型用途，并各举一个具体场景。
3. 看懂一个 `.github/workflows/*.yml` 最小示例，指出触发条件、job、step 分别在哪。
4. 判断一个需求适不适合用 GitHub Actions，并知道公开/私有仓库的免费额度差异。

## 学习目标

### 笔记类型
概念笔记

### 学习深度
入门

### 用户基础
零基础

## 研究计划

### 探索方向
1. **概念与定位**：GitHub Actions 是什么、和 CI/CD 的关系、核心概念模型（workflow/job/step/runner/event/action）。
2. **典型用途与场景**：CI 测试、构建发布、自动部署、定时任务、PR/Issue 自动化，以及官方/社区常见工作流模板。
3. **上手与边界**：最小 YAML 示例、免费额度与限制、常见坑与误区。

### 重点收集
- **核心概念**: workflow、event/trigger、job、step、runner、action、secret、matrix、artifact
- **实战代码**: 一个最小 `.github/workflows/ci.yml` 完整示例（先展示完整文件再逐段解释）
- **常见坑**: 权限（permissions）、secrets 用法与安全、runner 环境差异、计费分钟数、YAML 缩进
- **工具链**: GitHub 仓库内 `.github/workflows/` 目录、GitHub Marketplace Actions、GitHub 官方文档

### 信源偏好
- 官方文档: 是（docs.github.com 官方文档优先）
- 技术博客: 是
- 社区讨论: 是
- 学术论文: 否

## 查重记录

- **阶段**: 首次查重（intent），报告见 `overlap_intent.md`
- **候选**: 仅 1 个文件 `workspace/fuwari-astro-github-deploy/output/final_note.md`（8 处命中，主题是 Astro 博客自动部署，GitHub Actions 仅作发布链路中一环被提及，不是 Actions 的概念讲解）
- **选择**: **CREATE 新建**。理由：候选主题不同、不覆盖「GitHub Actions 是什么/能干什么」；该稿可作为后续 P1/P2 的真实案例素材参考，但不合并、不引用为知识来源。
- **处理**: 新建独立笔记，不修改候选文件。
- **P3 第二次查重（outline）**: 报告见 `overlap_outline.md`。命中 3 个候选项（deeptutor、new-api-relay-station、虚拟机的概念和使用），均只匹配「github」「核心概念」「工作」等泛词，与 GitHub Actions 主题无关。决定维持 **CREATE 新建**，不合并、不引用，不修改候选文件。

## 备注

- 用户原话：「我想学习GitHub Actions,主要是想知道这个是什么？能干什么？」——核心诉求是概念理解与用途认知，不是立刻写生产 workflow。
- 用户未指定发布位置，按项目约定只写工作区。
- 写作遵循 `.ai/guides/obsidian/note-style.md` 的入门优先契约：结论先行、比喻先于术语、术语首次出现即解释、概念与进阶操作分离、抽象概念给可见落点。
