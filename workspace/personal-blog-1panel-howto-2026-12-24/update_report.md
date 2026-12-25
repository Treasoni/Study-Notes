# 1Panel 补充章节核验记录

- 检索日期：2026-12-24。界面以当前 1Panel v2 官方文档为准；没有读取或操作用户实际面板，未执行部署。
- [OpenResty](https://docs.fit2cloud.com/1panel/user_manual/appstore/openresty/) 与 [创建网站](https://docs.fit2cloud.com/1panel/user_manual/websites/website-create/)：OpenResty 可在应用商店安装，常规监听端口是 80 和 443。已经在使用的服务优先复用。创建静态网站需要指定域名，代号用于标识目录；它是与运行环境和反向代理并列的部署类型，不要求创建数据库或 FTP。
- [网站配置](https://docs.fit2cloud.com/1panel/user_manual/websites/website-config-basic/) 与 [1Panel 更新记录](https://docs.fit2cloud.com/1panel/changelog/)：界面提供运行目录、默认文档与 HTTPS 设置，文件模块支持解压与文件操作。部署只依赖所选目录之下的静态产物，不依赖写死的 `/opt` 路径。更新建议保留目录外备份，避免只覆盖文件导致旧文件继续可访问。
- [1Panel 证书申请](https://docs.fit2cloud.com/1panel/user_manual/websites/certificate-create/) 与 [Let’s Encrypt 验证方式](https://letsencrypt.org/docs/challenge-types/#http-01-challenge)：HTTP 验证需要选 ACME 账户且公开 TCP 80 可达。证书签发后必须在对应站点启用，不是面板自身的 HTTPS 设置；访客浏览 HTTPS 通常走 TCP 443。
