# 笔记重合检查

GitHub Actions workflow 自动部署 CI/CD 定时任务

建议 LINK，请用户选择新建、补旧文、链接或合并。

## /Users/zhqznc/Documents/项目/workspace/fuwari-astro-github-deploy/output/final_note.md:359 · 4.4 把发布脚本装上，先演练再打开定时器
匹配词：actions、github、workflow、动部、定时、自动、部署

> [成功运行查询](https://docs.github.com/en/rest/actions/workflow-runs#list-workflow-runs-for-a-workflow) · [单一产物下载](https://cli.github.com/manual/gh_run_download) · [rsync 同步选项](https://download.samba.org/pub/rsync/rsync.1.html)。同步排除证书挑战目录 `.well-known/`、可能由面板管理的 `.u

## /Users/zhqznc/Documents/项目/workspace/fuwari-astro-github-deploy/output/final_note.md:468 · 5.2 哪里出错就检查哪一段
匹配词：actions、github、任务、动部、定时、自动、部署

> 若要紧急停止自动更新，在服务器执行 `sudo systemctl disable --now blog-deploy.timer`，并用 `systemctl status blog-deploy.service` 看是否已有任务在跑；停定时器不会中断已开始的同步。确认服务不在写入后再按先前记录的备份或 1Panel 备份恢复，核对首页和文章。修复原因并验证新构建，才重新启用定时器。如果从备份恢复了旧文件但回到的是同一个构建，先推一个经确认的新提交，避免服务因已记录该运行而跳过部署。

## /Users/zhqznc/Documents/项目/workspace/fuwari-astro-github-deploy/output/final_note.md:395 · 4.4 把发布脚本装上，先演练再打开定时器
匹配词：actions、github、动部、定时、自动、部署

> 最后保存定时文件 `/etc/systemd/system/blog-deploy.timer`：

## /Users/zhqznc/Documents/项目/workspace/fuwari-astro-github-deploy/output/final_note.md:361 · 4.4 把发布脚本装上，先演练再打开定时器
匹配词：actions、github、动部、定时、自动、部署

> 保存服务文件 `/etc/systemd/system/blog-deploy.service`。服务首次必须带 `--dry-run`，`StateDirectory` 是 systemd 为服务准备的状态存储，和公网目录分开。

## /Users/zhqznc/Documents/项目/workspace/fuwari-astro-github-deploy/output/final_note.md:416 · 4.4 把发布脚本装上，先演练再打开定时器
匹配词：actions、github、动部、定时、自动、部署

> 看到定时器的下一次触发时间，才算自动发布接上。真实更新时间还要加上 GitHub 的排队、构建与下载，不承诺精确五分钟。[systemd.timer 触发规则](https://man7.org/linux/man-pages/man5/systemd.timer.5.html)

## /Users/zhqznc/Documents/项目/workspace/fuwari-astro-github-deploy/output/final_note.md:296 · 4.4 把发布脚本装上，先演练再打开定时器
匹配词：actions、github、动部、定时、自动、部署

> 保存为 `/usr/local/bin/blog-pull`。脚本只查 `blog.yml` 在 `main` 上 **推送且成功**的运行。它先把产物放进临时目录，不执行下载的任何文件；只有首页存在、构建标识吻合时，才镜像网页。`--dry-run` 只列出计划，不写网站。

## /Users/zhqznc/Documents/项目/workspace/fuwari-astro-github-deploy/output/final_note.md:434 · 5.1 做一次真正的更新
匹配词：actions、github、动部、定时、自动、部署

> 记下最后输出的完整提交号。GitHub 的 Actions 页面应显示同一个提交的绿色运行。在该次构建结束后等服务器定时下载，不提前手动执行发布，才能验证定时器真的在工作。打开公网文章，看文字更新；再比较 `__build.txt`。以下 `blog.example.com` 换成自己的域名：

## /Users/zhqznc/Documents/项目/workspace/fuwari-astro-github-deploy/output/final_note.md:393 · 4.4 把发布脚本装上，先演练再打开定时器
匹配词：actions、github、动部、定时、自动、部署

> 演练通过」才算通过；预计会新增首页、文章文件等，并删除测试页。如果列出其他站点文件、大量意外删除或运行失败，**不要打开定时器**。演练通过后，编辑同一份服务，只去掉 `ExecStart` 末尾的 ` --dry-run`，重新运行 `daemon-reload` 和 `start`。查看日志有「已发布」，再从浏览器打开官网首页和文章。服务是执行一次就退出的，成功后状态显示 `inactive` 并不等于失败。[systemd 服务环境与凭据](https://www.freedesktop.org/softwa

