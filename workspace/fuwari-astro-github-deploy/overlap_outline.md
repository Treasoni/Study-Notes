# 笔记重合检查

Fuwari 双平台 锁文件 Astro 5.13.10 PowerShell 文章 AI 页脚 GitHub Actions 静态制品 1Panel systemd 拉取 回退

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:190 · 以后发文章：新建一版，不覆盖旧版
匹配词：astro、fuwari、回退、文件、文章、静态

> 如果新版打不开或内容不对，把 `root` 改回 `r01`，重新校验、重载，然后从外网确认原首页和文章恢复。新旧目录分开，已从新版删掉的文件就不会因为覆盖式上传而留在线上；但如果旧版含有必须撤下的隐私内容，**不要回退到含该内容的版本**。旧版本只留在独立目录，不放进正在对外提供的目录下。

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:16 · 先搞清楚三个操作地点
匹配词：astro、fuwari、文件、文章、静态

> 把 `dist/` 想成已经印好的书：Markdown 文章、主题和构建工具是排版车间，腾讯云服务器是书架，**只把印好的书放上去**。正式名称是「静态部署」：构建工具事先把文章变成 HTML、CSS、JavaScript 和图片文件，访客打开网站时，服务器直接把现成文件发出去。

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:188 · 以后发文章：新建一版，不覆盖旧版
匹配词：5、astro、fuwari、文章、静态

> 第一次上线后，发文章不是重新装服务。**改 Markdown → 本地重新构建 → 上传到新的版本目录 → 检查内容和权限 → 切换网站目录 → 验收。** 举例：用第 3 步把目录名里的 `r01` 改成 `r02`，确认 `/srv/blog/releases/r02/index.html` 存在。然后只把本站 Caddyfile 的 `root` 从 `r01` 改成 `r02`，按第 5 步校验并重载。域名、证书、Caddy 的数据目录都不用改。

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:172 · 5. 域名管理台与服务器终端：解析、重载、验收
匹配词：5、astro、fuwari、文章、静态

> **成功标志：**HTTP 返回跳转到 HTTPS，HTTPS 首页返回 `200` 且浏览器没有证书警告。再点进一篇文章、刷新文章深链接、打开图片并试一次站内搜索。发现证书报错时不要用 `curl -k` 把错误压掉，那样没有验证安全连接。[curl 参数说明](https://curl.se/docs/manpage.html)

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:86 · 2. 本地终端：创建博客并生成 `dist/`
匹配词：astro、fuwari、文件、文章、静态

> s/blog`，否则改成向导显示的实际目录。站名和导航可在 `src/config.ts` 调整；确定正式域名后，在 `astro.config.mjs` 里把现有 `site` 的值换成真实的 `https://你的域名`，保留其余配置。在 `src/content/posts/` 先放一篇无私人内容的测试文章；想从模板生成文件，运行 `pnpm new-post first-post`，然后打开生成的文章修改标题和正文。

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:94 · 2. 本地终端：创建博客并生成 `dist/`
匹配词：astro、fuwari、文件、文章、静态

> **成功标志：**终端显示本地预览地址，浏览器能打开首页、测试文章和站内搜索。预览完成后按 `Ctrl+C` 停止。上线前删掉不想保留的模板示例，重新构建。只复制审阅过的 Obsidian 文章，双链和图片先在预览中确认能打开。文章列表里看不见某篇草稿，不等于附件没被带进产物；检查 `dist/` 里的文件、RSS、搜索等入口，确认没有私人截图、密钥或敏感信息。上传前运行 `find ./dist -type l -print`：按本手册用 `scp -r` 时应无输出，因为递归复制会跟随软链接。[OpenSSH 

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:18 · 先搞清楚三个操作地点
匹配词：astro、fuwari、文件、文章、静态

> *本地终端** | 在自己的电脑构建博客、预览、上传。 | 出现 `dist/index.html`，预览里能看见首页和文章。 |
> | **服务器终端** | 通过 SSH（远程登录）进入 Linux，把文件放到网站目录，再配置 Caddy。 | Caddy 能读到首页；从外网用正式域名打开 HTTPS 页面。 |

## /Users/zhqznc/Documents/项目/workspace/personal-blog-astro/output/final_note.md:176 · 打不开时，按错误位置排查
匹配词：astro、fuwari、文件、文章、静态

> `index.html` 是否在同一层，再用 `sudo -u caddy test -r` 检查实际权限。若只坏在某篇文章或资源，再核对它在构建产物里的路径和 Astro 的站点路径设置。 |
> | 首页正常，文章样式或搜索坏了 | 先用本地生产预览复现。如果本地正常，核对是否传了整个 `dist/`，而不是只传 `index.html`，并在浏览器看失败请求所指的文件是否真的存在。 |

