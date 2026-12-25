## 4. 让腾讯云和 1Panel 自动更新网站

把 1Panel 的静态站点当成展示柜，它只读取已经排好的网页。这里用**出站拉取**：腾讯云每隔几分钟问 GitHub 有没有新成品，下载并核对后再放进展示柜。**不用给 GitHub 配置服务器 SSH 密钥，也不用为了自动部署放宽 SSH 入站。** 下文服务器命令以已有 1Panel、支持 `sudo` 的 Ubuntu 22.04/24.04 或 Debian 12 为例，需要 systemd 247 或更新版。先检查实际系统，不在 Mac 或 Windows PowerShell 里执行这些 Linux 命令。

### 4.1 先用一张测试页确认 1Panel 的目录

1. 看腾讯云实例实际地域。中国大陆节点公开上线前先按[腾讯云备案指引](https://cloud.tencent.com/document/product/243/39038)核对备案或接入要求。具备条件后，在域名 DNS 添加指向该实例公网 IPv4 的 `A` 记录；没有已验证的 IPv6 不加 `AAAA`。CVM 安全组或轻量应用服务器防火墙、系统防火墙只按需放行访客的 `80/443`，不要动管理端口的权限。[腾讯云安全组说明](https://cloud.tencent.com/document/product/213/15377)
2. **1Panel 网页** → 网站 → 创建网站 → **静态网站**，填博客域名，给它独立代号，例如 `my-blog`。在该站的「配置 → 网站目录」看根目录和运行目录，在「默认文档」确认 `index.html`。面板实际取文件的文件夹叫 **文档根目录**。如果配置里显示的是 OpenResty **容器内**路径，用网站列表的目录链接到文件管理器核对实际的**宿主机**路径，不能把容器路径照抄进脚本。[创建静态网站](https://1panel-dev.github.io/docs/v2/user_manual/websites/website_create/) · [目录和默认文档](https://1panel-dev.github.io/docs/v2/user_manual/websites/website_config_basic/)
3. 用面板文件管理器，在该文档根目录创建 `where-am-i.txt`，内容写 `my-blog-test`，从浏览器访问你域名的 `/where-am-i.txt`。在腾讯云终端也能用绝对路径读到同一个文件才继续。这一步能发现「文件放到了另一层目录」「域名进了别的网站」等问题。证书模块按指引申请或导入匹配域名的证书，绑定到该静态站；从公网确认 HTTPS 测试页正常再启用跳转。[1Panel 证书申请](https://1panel-dev.github.io/docs/v2/user_manual/websites/certificate_create/)

> [!warning] 只对新建、专用的博客文档根目录启用自动镜像
> 同步会删除不在新版产物里的旧网页，例如刚才的测试页。不要选 1Panel 安装目录、整个 `sites`、别的网站或有手工上传内容的共用目录。不要把备份、凭据、源代码放进去。

### 4.2 建一个只负责发布的账户

**腾讯云 Linux 终端。** 先检查 `cat /etc/os-release` 和 `systemctl --version`，确认符合本章条件。下面 `WEBROOT` 是实际测试通过的目录；把示例换掉，再逐行检查。`blogdeploy` 是专用的 Linux 服务账户，不是服务器登录账号。

```bash
sudo apt update
sudo apt install gh rsync acl
gh --version
sudo useradd --system --user-group --no-create-home --shell /usr/sbin/nologin blogdeploy

WEBROOT='/改成你刚验证通过的宿主机文档根目录'
sudo realpath -e -- "$WEBROOT"
sudo cat -- "$WEBROOT/where-am-i.txt"
```

若 `useradd` 报账号已存在，先核对它确实是本教程的专用账号，再继续。`realpath` 输出必须是测试通过的绝对路径；若有链接或多余斜杠，把 `WEBROOT` 改成实际规范化路径后再验证。系统自带的 `gh` 如果太旧不认命令，按 [GitHub CLI 官方 Linux 安装说明](https://github.com/cli/cli/blob/trunk/docs/install_linux.md)安装，而不是装第三方上传插件。

**确认路径、且只装了新建测试站内容之后**才做备份、标记和授权。ACL 是给单个账户加权限，不改全站用户。备份目录命令会打印其位置，请记下：

```bash
BACKUP=$(sudo mktemp -d /var/backups/blog-before.XXXXXX) &&
sudo cp -a -- "$WEBROOT" "$BACKUP/index" &&
printf '备份：%s\n' "$BACKUP"
```

```bash
sudo touch -- "$WEBROOT/.blog-deploy-managed"
sudo setfacl -m u:blogdeploy:rwx -- "$WEBROOT"
sudo -u blogdeploy test -w "$WEBROOT" && echo '发布目录可写'
```

如果最后不显示「可写」，先用 `namei -l "$WEBROOT"` 找到具体不能穿过的父目录，由管理员只在那一级对 `blogdeploy` 补目录穿越权限（`--x`），重新验证。不要递归改整个 OpenResty 目录的所有权，也不要 `chmod 777`。

### 4.3 发一个只读令牌，保存到服务器

在 GitHub → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** 建立有到期日的令牌。`Resource owner` 选博客仓库所属账号；仓库访问只选这个博客；**Repository permissions → Actions：Read-only**，不加写权限。组织仓库可能需要管理员批准。它只用来读成功的运行和下载产物，不是 GitHub Actions Secrets、也不是腾讯云密码。[GitHub 令牌管理](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) · [下载权限](https://docs.github.com/en/rest/actions/artifacts#download-an-artifact)

在服务器登录终端运行下列命令。`read -s` 会隐藏输入。在提示处粘贴令牌并按回车，**不要把令牌写进命令、聊天、配置示例或仓库**。文件由 root 持有，systemd 运行时只把读取权限交给该服务。

```bash
sudo -v
sudo install -d -m 0755 /etc/blog-deploy
sudo bash -c 'umask 077; read -rsp "GitHub 只读令牌: " token; echo; test -n "$token" && printf "%s\n" "$token" > /etc/blog-deploy/github-token'
sudo chmod 0600 /etc/blog-deploy/github-token
```

`sudoedit /etc/blog-deploy/settings`，保存下面两行；把示例换成第三章仓库与本章实际路径。后面的配置和脚本同样用 `sudoedit 路径` 保存，不需要把脚本传进博客仓库。

```ini
BLOG_REPO=OWNER/my-blog
WEBROOT="/改成你刚验证通过的宿主机文档根目录"
```

### 4.4 把发布脚本装上，先演练再打开定时器

保存为 `/usr/local/bin/blog-pull`。脚本只查 `blog.yml` 在 `main` 上 **推送且成功**的运行。它先把产物放进临时目录，不执行下载的任何文件；只有首页存在、构建标识吻合时，才镜像网页。`--dry-run` 只列出计划，不写网站。

```bash
#!/usr/bin/env bash
set -euo pipefail
die() { printf '%s\n' "$*" >&2; exit 1; }

: "${BLOG_REPO:?未配置 BLOG_REPO}" "${WEBROOT:?未配置 WEBROOT}"
: "${STATE_DIRECTORY:?请通过 systemd 启动}" "${CREDENTIALS_DIRECTORY:?缺少令牌}"
state="$STATE_DIRECTORY"
[[ "$BLOG_REPO" =~ ^[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+$ ]] || die '仓库应为 OWNER/REPO'
[[ "$WEBROOT" == /* && "$WEBROOT" != / && "$(realpath -e -- "$WEBROOT")" == "$WEBROOT" ]] || die '站点路径不正确'
[[ -d "$WEBROOT" && -w "$WEBROOT" && -f "$WEBROOT/.blog-deploy-managed" ]] || die '缺少站点标记或写权限'

dry=0
case "${1:-}" in
  '') ;;
  --dry-run) dry=1 ;;
  *) die '仅支持无参数或 --dry-run' ;;
esac

export GH_PROMPT_DISABLED=1
export GH_TOKEN="$(<"$CREDENTIALS_DIRECTORY/github-token")"
[[ -n "$GH_TOKEN" ]] || die '令牌文件为空'

latest=$(gh api --hostname github.com --method GET \
  "repos/$BLOG_REPO/actions/workflows/blog.yml/runs" \
  -f branch=main -f event=push -f status=success -F per_page=1 \
  --jq '.workflow_runs[0] | select(. != null) | [.id, .head_sha] | @tsv')
[[ -n "$latest" ]] || die 'main 还没有成功的 Build blog'
read -r run sha <<< "$latest"
[[ "$run" =~ ^[0-9]+$ && "$sha" =~ ^[0-9a-f]{40}$ ]] || die '运行号或提交号不正确'

if [[ "$dry" -eq 0 && -f "$state/live" && "$(<"$state/live")" == "$run $sha" ]]; then
  echo "已发布 ${run}，跳过"
  exit 0
fi

incoming=$(mktemp -d "$state/incoming.XXXXXX")
trap 'rm -rf -- "$incoming"' EXIT
gh run download "$run" --repo "github.com/$BLOG_REPO" --name blog-dist --dir "$incoming"
unset GH_TOKEN
[[ -s "$incoming/index.html" && -f "$incoming/__build.txt" ]] || die '产物缺少首页或版本文件'
[[ -z "$(find "$incoming" -type l -print -quit)" ]] || die '拒绝含软链接的产物'
[[ "$(<"$incoming/__build.txt")" == "$sha" ]] || die '产物提交号与构建不一致'

sync_web() {
  rsync -rc --delay-updates --delete-delay --chmod=D755,F644 \
    --exclude='/.blog-deploy-managed' --exclude='/.well-known/' --exclude='/.user.ini' \
    "$@" -- "$incoming/" "$WEBROOT/"
}

if [[ "$dry" -eq 0 ]]; then
  sync_web
  printf '%s %s\n' "$run" "$sha" > "$state/live.next"
  mv -- "$state/live.next" "$state/live"
  echo "已发布 $run $sha"
else
  sync_web --dry-run --itemize-changes
  echo "演练通过，未写站点：$run $sha"
fi
```

[成功运行查询](https://docs.github.com/en/rest/actions/workflow-runs#list-workflow-runs-for-a-workflow) · [单一产物下载](https://cli.github.com/manual/gh_run_download) · [rsync 同步选项](https://download.samba.org/pub/rsync/rsync.1.html)。同步排除证书挑战目录 `.well-known/`、可能由面板管理的 `.user.ini` 和站点标记。延迟更新减少新旧文件混杂，不代表整站原子切换。

保存服务文件 `/etc/systemd/system/blog-deploy.service`。服务首次必须带 `--dry-run`，`StateDirectory` 是 systemd 为服务准备的状态存储，和公网目录分开。

```ini
[Unit]
Description=Pull the latest successful Fuwari build
Wants=network-online.target
After=network-online.target

[Service]
Type=oneshot
User=blogdeploy
EnvironmentFile=/etc/blog-deploy/settings
LoadCredential=github-token:/etc/blog-deploy/github-token
StateDirectory=blog-deploy
StateDirectoryMode=0700
ExecStart=/usr/local/bin/blog-pull --dry-run
TimeoutStartSec=120
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=full
UMask=0022
```

```bash
sudo chmod 0755 /usr/local/bin/blog-pull
sudo bash -n /usr/local/bin/blog-pull
sudo systemd-analyze verify /etc/systemd/system/blog-deploy.service
sudo systemctl daemon-reload
sudo systemctl start blog-deploy.service
sudo journalctl -u blog-deploy.service -n 60 --no-pager
```

在日志里看见「演练通过」才算通过；预计会新增首页、文章文件等，并删除测试页。如果列出其他站点文件、大量意外删除或运行失败，**不要打开定时器**。演练通过后，编辑同一份服务，只去掉 `ExecStart` 末尾的 ` --dry-run`，重新运行 `daemon-reload` 和 `start`。查看日志有「已发布」，再从浏览器打开官网首页和文章。服务是执行一次就退出的，成功后状态显示 `inactive` 并不等于失败。[systemd 服务环境与凭据](https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html#LoadCredential=)

最后保存定时文件 `/etc/systemd/system/blog-deploy.timer`：

```ini
[Unit]
Description=Check for a new Fuwari build every five minutes

[Timer]
OnBootSec=2min
OnUnitActiveSec=5min
Unit=blog-deploy.service

[Install]
WantedBy=timers.target
```

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now blog-deploy.timer
systemctl list-timers --all blog-deploy.timer
```

看到定时器的下一次触发时间，才算自动发布接上。真实更新时间还要加上 GitHub 的排队、构建与下载，不承诺精确五分钟。[systemd.timer 触发规则](https://man7.org/linux/man-pages/man5/systemd.timer.5.html)
