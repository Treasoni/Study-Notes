# 笔记重合检查

Home Assistant 商业使用 Apache 2.0 商标 套壳 3D 可视化

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/workspace/deeptutor/output/final_note.md:446 · 第 3 章：核心玩法 —— 建知识库、出题、可视化与深研
匹配词：0、2、可视、视化

> 部署完成（第 2 章）之后，你已经能打开 http://127.0.0.1:3782 和 DeepTutor 聊天了。但"聊天"只是入口——真正让它区别于普通聊天工具的是 **Knowledge Center（知识中心）**：把教材上传成可检索的知识库，再让同一个运行时去出题、解题、可视化、深研。这一章就围绕这个核心玩法展开：先建知识库，再做带引用的问答，然后依次玩转出题、可视化、解题与深研。Chat、Ask Questions、Quiz、Visualize、Solve、Research 这些能力共享同一套运行时与

## /Users/zhqznc/Documents/项目/workspace/xiaohongshu-douyin-tools/output/final_note.md:875 · 7.2.3 许可证红线：自定义「非商业学习使用许可证 1.1」
匹配词：2、apache、使用、商业

> MediaCrawler 没有用 MIT/Apache/GPL 这类标准 OSI 协议，而是自带一份自定义许可，核心限制是两条：**仅学习研究用途；禁止商用与大规模爬取** [^c7-mr]。这不是措辞游戏——没有标准协议背书，「能不能商用」就不由你自行推断，而是要看许可正文。

## /Users/zhqznc/Documents/项目/workspace/hermes-home-assistant/output/final_note.md:338 · 本章来源
匹配词：0、assistant、home、使用

> SRC-01 `tools/homeassistant_tool.py`、SRC-02 `plugins/platforms/homeassistant/adapter.py`、SRC-10 `gateway/platforms/base.py`（均在 github.com/NousResearch/hermes-agent）；HMS-03 `website/docs/reference/toolsets-reference.md`；HMS-05 `website/docs/user-guide/features/

## /Users/zhqznc/Documents/项目/workspace/docker-ha-tutorial/output/final_note.md:1076 · 8.6 mosquitto.conf：MQTT 的「广播室规则」
匹配词：0、2、assistant、home

> 1. **`listener 1883 0.0.0.0`**：`0.0.0.0` 表示监听所有网卡。如果漏掉这一行，Mosquitto 默认只监听 `localhost`，容器外的 HA、Z2M 全都连不上。
> 2. **`allow_anonymous`**：`true` 只在纯测试环境用——局域网里任何设备都能发消息。生产环境改成 `false`，然后用 `mosquitto_passwd` 生成密码文件，在配置里加一行 `password_file /mosquitto/config/passwd`，并把容器内

## /Users/zhqznc/Documents/项目/workspace/docker-ha-tutorial/output/final_note.md:151 · 一、动手前：先过三项前置条件
匹配词：0、2、assistant、home

> 1. **Docker Engine ≥ 23.0.0**。先跑 `docker version`，确认 Server 端版本号不小于 23 即可。
> 2. **仅限 Linux**。Docker Desktop（macOS / Windows 的 Docker 桌面版）不可用。HA 容器需要 host 网络与完整设备访问，Docker Desktop 跑在虚拟机层上给不了这些。
> 3. **防火墙放行 8123 端口**。HA 的 Web 界面默认监听 TCP 8123。Ubuntu 上用 ufw 放行：

## /Users/zhqznc/Documents/项目/workspace/ventoy-usage/output/final_note.md:686 · 7.2 插件体系：一切配置落在 ventoy.json
匹配词：2、使用、可视、视化

> 主题、菜单、上述全局控制等高级功能都以**插件**形式提供，实际载体是一个 JSON 配置文件。官方提供可视化配置器 **VentoyPlugson** 帮你生成和修改，不必手写 JSON。文件位置是高频坑：`ventoy.json` 必须放在**第一分区（镜像数据区）的 `\ventoy\ventoy.json`**，不能放进 32MB 的 VTOYEFI [^c7-2]。

## /Users/zhqznc/Documents/项目/workspace/hermes-home-assistant/output/final_note.md:3111 · 本章来源
匹配词：0、2、assistant、home

> [^c9-1]: `COM-16`，https://community.simon42.com/t/ha-mcp-macht-den-kontext-voll/88707 ，post 1（Mathias42）、post 2（Mercator，`110k Tokens` 的出处）与 post 3（转述 Claude 回答）。全文快照已落盘。
> [^c9-2]: `COM-22`，https://community.home-assistant.io/t/736566 ，post 1 / 2 / 11 / 14（另 po

## /Users/zhqznc/Documents/项目/workspace/hermes-home-assistant/output/final_note.md:1409 · 5.2 鉴权：LLT bearer 优先
匹配词：2、assistant、home、使用

> 1. 进入「用户资料 > 安全」标签页。
> 2. 在「长期访问令牌」下选「创建令牌」。
> 3. 复制令牌，配置 MCP 客户端时使用。


## 处理决定（自动模式）

- **候选**: 命中 deeptutor（可视化章节）、xiaohongshu-douyin-tools（自定义非商业许可）、docker-ha-tutorial（HA 部署）、ventoy-usage（插件配置）、hermes-home-assistant（HA 集成）等，匹配词均为「Home Assistant / 使用 / 可视化 / 许可证」等通用词。
- **选择**: 继续 **CREATE 新建**（与 `overlap_intent.md` 一致）。理由：候选不含"HA 商业化许可证 + 套壳架构 + 3D 可视化选型"的组合结论；`xiaohongshu-douyin-tools` 的 MediaCrawler 非商业许可案例可作为同类风险类比，正文可顺带引用，但不合并。
- **处理**: 大纲按新建笔记推进，不改动任何候选文件。
