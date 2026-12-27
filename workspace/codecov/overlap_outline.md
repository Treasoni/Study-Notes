# 笔记重合检查

Codecov 代码覆盖率 PR 评论 codecov.yml 状态检查 token patch coverage

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/workspace/deepseek-harness-plugin-workshop/output/final_note.md:378 · 5.5 错误排查表
匹配词：patch、yml、检查、覆盖

>  排查命令 / 动作 |
> |---|---|---|
> | `plugin loaded!` 一直不出现 | 拼写错 / patch `name` 不是绝对路径 | 先查 `src/index.ts` 路径与 `export const name` 拼写，再 `--dump-config` 看有没有 `git-log` 行 |
> | 模型列表里没有 `git_log` | `inject` 的 tools 服务未就绪（PENDING 不加载） | 检查 `export const inject = ['tools']`

## /Users/zhqznc/Documents/项目/workspace/docker-compose-linux-install/output/final_note.md:1002 · 五、服务状态检查：systemctl status docker
匹配词：态检、检查、状态

> 关注第一行状态：

## /Users/zhqznc/Documents/项目/workspace/docker-compose-linux-install/output/final_note.md:996 · 五、服务状态检查：systemctl status docker
匹配词：态检、检查、状态

> 最后确认守护进程本身运行正常：

## /Users/zhqznc/Documents/项目/workspace/docker-compose-linux-install/output/final_note.md:1010 · 五、服务状态检查：systemctl status docker
匹配词：态检、检查、状态

> `Active: active (running)` 就是健康状态。两个可快速判断的关键词：**Active 是否 running**（服务在跑）、**Loaded 里是否 enabled**（对应第三节的开机自启）。想在脚本里判断，用下面两条更省心：

## /Users/zhqznc/Documents/项目/workspace/harness-project-setup/output/final_note.md:635 · 7.1 补丁树：dsh 没有「一份完整配置」
匹配词：patch、yml、覆盖

> profile.bundles` 列表命名的每个 bundle 补丁；
> 2. **profile 自身 `cordis.patch.yml`**（`$DSH_HOME/profiles/<名字>/cordis.patch.yml`）；
> 3. **home 级 `$DSH_HOME/cordis.patch.yml`**（机器级偏好，所有 profile 共享）；
> 4. **`--patch <path>` 覆盖层**（按 argv 顺序）。

## /Users/zhqznc/Documents/项目/workspace/searxng-hermes/output/final_note.md:674 · 6.5 引文对照（原文 / 中译 / 出处）
匹配词：coverage、yml、覆盖

> [^c6-a]: 出厂 `settings.yml` 的 `server:` 覆盖项（`l2-10_searx-settings-default.yml:88-97`）
> [^c6-b]: SearXNG Docs · settings · `engines.remove` / `engines.keep_only`（`l2-3_settings.html:502-533`）
> [^c6-c]: SearXNG Search Skill · Engine coverage（`l3-4_searxng-search-SK

## /Users/zhqznc/Documents/项目/workspace/deepseek-harness-plugin-from-scratch/output/final_note.md:866 · 7.2 四层补丁树：后层整行替换
匹配词：patch、yml、覆盖

> | ① | bundles 各层 | 按 profile 声明的列表顺序，逐 bundle 应用各自的 `cordis.patch.yml` |
> | ② | profile 的 `cordis.patch.yml` | profile 目录里自己的 patch，覆盖 bundle 层 |
> | ③ | home 级 | Harness home 层面的通用配置 |
> | ④ | `--patch` 叠加 | 命令行临时追加的 patch，优先级最高 |

## /Users/zhqznc/Documents/项目/workspace/deepseek-harness-plugin-from-scratch/output/final_note.md:475 · 4.4 在 patch 的 `config` 块传值
匹配词：patch、yml、代码

> 配置值不写在代码里，而是由 patch 的 `config` 块传进来。回到第 2 章的 `dev-cordis.patch.yml`，给 `git-log` 条目补上 `config`，键名与 interface 字段一一对应[^S6]：

