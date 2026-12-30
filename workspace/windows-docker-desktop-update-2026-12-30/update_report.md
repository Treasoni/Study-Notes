# update_report — Windows Docker Desktop 安装指南（国内网络版）

- 项目目录：`workspace/windows-docker-desktop-update-2026-12-30/`
- 模式：`integrate`（单篇更新，auto 审阅）
- 日期：2026-12-30
- 目标：`docker/Windows-DockerDesktop安装指南-国内网络版.md`（拟写回，待用户授权）
- 原始备份：`workspace/windows-docker-desktop-update-2026-12-30/original.md`（SHA256 `549e07a65e465f8831e6baa254832cf7e11de4d7eb471d001f952f5c503749b4`，与改前原文件一致）
- 草稿：`workspace/windows-docker-desktop-update-2026-12-30/updated_note.md`
- 差异预览：`workspace/windows-docker-desktop-update-2026-12-30/preview.diff`（+143 / −71 行）

## 一、改动摘要

1. **系统要求（1.1）**
   - Windows 版本：`Windows 10 64位 (19044+)` → `Windows 10 22H2 (19045) / Windows 11 23H2 (22631)+`，并新增 Windows 10 已于 2025-10-14 结束支持的警示。
   - 系统类型：保留 Pro/Enterprise/Education，补充 Home 版仅支持 Linux 容器。
   - 内存：最低 `4GB → 8GB`，推荐 `8GB+ → 16GB+`。
   - 硬盘：标注为官方未规定固定值、建议值。
   - CPU 虚拟化补充 SLAT；新增 WSL 2.1.5+ 要求与 LanmanServer 服务说明。

2. **WSL 安装（1.2）**
   - 流程改为 `wsl --install` → 重启 → `wsl --update` + `wsl --version`；`wsl --set-default-version 2` 标为可选。
   - 补充已安装过 WSL 时 `wsl --install` 只显示帮助的处理方式与版本要求。
   - 虚拟机平台 DISM 步骤标注为备选；验证步骤新增 `wsl --version`。

3. **下载章节（二）**
   - 2.3 由“国内镜像站下载”改写为“关于第三方下载渠道”的警示（镜像站不提供 Docker Desktop 安装包，Docker Toolbox 已停更）。
   - 2.4 由已 404 的 GitHub Releases 链接替换为官方 Release Notes 与下载页，并注明旧链接失效。
   - 2.2 补充最新版本（4.103.0，2026-12-15）、安装包大小与 SHA256 校验提示。

4. **安装步骤（三）**
   - 步骤 1 补充 4.97+ 默认 per-user 安装（无需管理员权限）与 all-users 选择条件。
   - 步骤 2 Configuration 示意改为新安装器的安装范围 + 后端选择（WSL 2 / Hyper-V / Docker VMM），旧版勾选框仅作提示。
   - 步骤 3 删除“下载 WSL2 内核更新包”的过时说法。
   - 步骤 4 由“Close and restart 重启”改为“Close 后手动启动 Docker Desktop（不会自动启动）”。
   - 新增步骤 6（可选）命令行安装参数：`--user`、`--accept-license`、`--backend=wsl-2`。
   - 流程图同步更新。

5. **镜像加速器（四）**
   - 4.1 配置示例 JSON 用 `xuanyuan / 1ms.run / daocloud / free.hubfast.cn` 替换 `1panel.live`；验证预期输出同步更新。
   - 4.2 按 2026-12-30 本机 `curl` 实测重写可用源表：新增 hubfast、dockerproxy.link；1Panel 降为 ⚠️ 受限（403）；南京大学标为受限（403）；补充网易、简行镜像、dockerproxy.net 无法连接。
   - 新增三条说明：镜像源自测命令、厚浪镜像不能填入 `registry-mirrors`、`registry-mirrors` 只加速 Docker Hub。

6. **排错章节（五～七）**
   - 5.2 流程图去掉“尝试国内镜像站”。
   - 5.3/5.4 的 WSL 内核更新由 `aka.ms/wsl2kernel` 改为 `wsl --update` / WSL GitHub Releases，并加入 `wsl --version` 检查。
   - 5.5 问题 3 补充“多个源按顺序尝试，第一个不可达会直接失败”的注意事项与 DNS 排错笔记链接。
   - 第七章排查流程中“检查 daemon.json”改为“检查 Docker Engine 配置”。

7. **关联与参考**
   - 第八章新增 `[[docker镜像拉取DNS解析超时排错]]`、`[[厚浪镜像HLmirror使用指南]]` 两条关系。
   - 参考资料更新官方链接（新安装文档路径、Release Notes、WSL Releases、Windows 10 生命周期），新增 dongyubin/DockerHub。
   - `updated` 改为 2026-12-30，追加 2026-12-30 更新记录，`created: 2026-03-29` 与个人笔记 callout 原样保留。

## 二、关键前后对照

| 项目 | 原文 | 更新后 | 依据 |
| --- | --- | --- | --- |
| Windows 版本 | Windows 10 64位 (19044+) / Windows 11 | Windows 10 22H2 (19045) / Windows 11 23H2 (22631)+，且需在维护期内 | Docker 官方安装页（2026-12-30 抓取） |
| 内存最低要求 | 4GB | 8GB | 同上 |
| WSL 要求 | 未提 | WSL 2.1.5+（ECI 需 2.6+） | 同上 |
| 安装器默认模式 | 未提 | 4.97+ 默认 per-user，安装后需手动启动 | Docker 安装页 / Release Notes 4.103.0 |
| 下载渠道 | GitHub Releases | 官方 Release Notes / 下载页（GitHub 链接实测 404） | 本机 curl 实测 |
| 镜像列表首项 | 1panel.live | xuanyuan.me、1ms.run、daocloud、free.hubfast.cn | 本机 curl `/v2/` 与 manifest 实测 |
| 1Panel 状态 | ✅ 可用 | ⚠️ 受限（403） | 本机实测 `/v2/`、manifest 均 403 |
| WSL 更新 | aka.ms/wsl2kernel | `wsl --update` + WSL GitHub Releases | 微软 WSL 安装文档（2026-10-23 更新） |

## 三、镜像源实测记录（2026-12-30，本机网络）

| 镜像源 | `/v2/` | manifest `library/alpine:latest` | 判定 |
| --- | --- | --- | --- |
| docker.xuanyuan.me | 401 Bearer | 200 | ✅ 可用 |
| docker.1ms.run | 401 Bearer | 401（正常鉴权） | ✅ 可用 |
| docker.m.daocloud.io | 401 Bearer | 401（正常鉴权） | ✅ 可用 |
| free.hubfast.cn | 200 | 200 | ✅ 可用 |
| dockerproxy.link | 200 | 200 | ✅ 可用 |
| docker.1panel.live | 403 | 403 | ⚠️ 受限 |
| docker.nju.edu.cn | 403 | — | ❌ 受限 |
| docker.mirrors.ustc.edu.cn | 000 | — | ❌ 无法连接 |
| hub-mirror.c.163.com | 000 | — | ❌ 无法连接 |
| docker.jiaxin.site | 000 | — | ❌ 无法连接 |
| dockerproxy.net | 000 | — | ❌ 无法连接 |
| registry.cyou | 000 | — | ❌ 无法连接（未列入正文） |
| proxy.vvvv.ee | 403 | — | ⚠️ 非 registry 端点，未列入正文 |
| mirror.houlang.cloud | 401 Bearer | 401 | 在线，但属前缀重写方案，正文只作说明 |

## 四、草稿检查

- `npm run note:check -- workspace/windows-docker-desktop-update-2026-12-30/updated_note.md --report .../note-check-report.md`：0 错误，23 警告。
- 警告构成：
  - 11 处代码块缺语言标识（沿用原文的 ASCII 示意图/对话框写法，非本次更新引入）。
  - 12 处双链在工作区草稿目录下无法解析（草稿不在 vault 的 `docker/` 目录；已逐条核对目标笔记在库中存在，写回原位后可正常解析）。
- 快速导航锚点与全部 `[[#...]]` 标题锚点未改动，章节标题保持原样。
- 未做真实 Obsidian 渲染预览（仅静态检查）。

## 五、未决问题与待核项

1. **“Continue without signing in”**：官方安装文档未描述登录界面文字，保留原笔记的界面描述（Docker Desktop 常见文案），未从 2026-12 一手来源逐字核实。
2. **Home 版支持**：官方系统要求条目只列 Pro/Enterprise/Education，另有一句“Windows Home or Education editions only allow you to run Linux containers”，正文按此折中表述。
3. **WSL 2.6+**：官方仅在 Enhanced Container Isolation 处提到 WSL 2.6+，正文作为高级功能要求列出。
4. **其他笔记的镜像源状态未同步**：`docker/DockerDesktop镜像加速器配置.md` 仍把 `docker.jiaxin.site`、`dockerproxy.net` 标为可用（本次实测无法连接）；不在本次授权范围，未修改。
5. 原笔记未加 `title`/`status` 等 frontmatter 字段，本次沿用原结构未补。

## 六、通读复核

- 已从头到尾通读，并连读改动前后段落：1.1 → 1.2、2.2 → 2.4、3.1 → 3.3、4.1 → 4.2、5.3 → 5.5、参考资料 → 更新记录，未发现重复段落、前后矛盾或丢失的独有信息。
- 个人笔记 callout 原样保留；原有的比喻、讲解风格与章节结构保持不变。

## 七、发布状态

- 2026-12-30 用户确认后已写回 `docker/Windows-DockerDesktop安装指南-国内网络版.md`（审阅码 `5c64fd0c...`，原文码 `549e07a6...`，`--baseline original.md --allow-missing`）。
- 写入后校验：目标文件 SHA256 `93a986e846043a43b8809dd6839109aeea8eb44dd652d6376bb47b33ac0569a3`，与 `updated_note.md` 一致；`note:check` 0 错误、11 项警告（均为原有 ASCII 代码块未标语言，无链接警告）。
- 发布时自动备份原文：`workspace/windows-docker-desktop-update-2026-12-30/.study-backups/549e07a65e465f8831e6baa254832cf7e11de4d7eb471d001f952f5c503749b4.md`。
