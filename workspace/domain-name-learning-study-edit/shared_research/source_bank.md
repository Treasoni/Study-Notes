# 《域名完全上手》共享来源库

查证日期：**2026-12-24**。以下均为一手资料；「适用」只表示支撑对应段落，不表示整章技术方案或实际服务已通过测试。

## 一、DNS 概念和查询

### DNS-01 · [IETF RFC 9499：DNS Terminology](https://www.rfc-editor.org/rfc/rfc9499.html)

适用：第 1、4、7 章。规范将递归、迭代、转介、委派和缓存分别定义。委派是父区写入针对子区的 NS 记录；权威答复和递归答复承担不同责任。TTL 是正常情况下可缓存的最长时间，已有缓存按旧值计时，不应把全部变更都视为必走相同轮数。正文保留解题所需分工，不背固定步数。

### DNS-02 · [ISC BIND 9：`dig` 手册](https://bind9.readthedocs.io/en/stable/manpages.html#dig-dns-lookup-utility)

适用：第 1、4、7 章。`dig` 能指定目标服务器、查询类型并展示响应内容；`+trace` 由工具自行沿转介链发起迭代查询，不是当前递归解析器内部的运行日志。可以用它确认委派链，再比较直接向权威查询与向所选递归器查询的差异。结果不同应结合记录类型、响应状态和 TTL，而不是马上判断是谁故障。

### DNS-03 · [腾讯云 DNSPod：添加子域名解析](https://cloud.tencent.cn/document/product/302/105665)

适用：第 4 章。该文档分开描述建立子域区、归属校验、在父区填写 NS 以及在子区添加业务记录。新增 TXT 是该服务在特定账户场景下的所有权核验，不是 DNS 协议对所有委派的要求。整理时可用此例明确谁管理哪段名字，同时注明同账号等情形按产品提示处理。

### DNS-04 · [Cloudflare：带 DNSSEC 迁移](https://developers.cloudflare.com/dns/dnssec/#migrate-to-cloudflare-with-dnssec-active)

适用：第 4、7 章。已启用 DNSSEC 的域名不能把更改 NS 当成孤立步骤，父区旧 DS 与新服务签名不匹配时，验证型解析器可能返回 `SERVFAIL`。厂商列出特定条件下的连续迁移及需要等待旧 DS、NS 缓存的路径。本笔记只提示先识别状态、采用实际服务商的迁移与回退说明，不承诺固定等待时间。

### DNS-05 · [Cloudflare Registrar：转入域名](https://developers.cloudflare.com/registrar/get-started/transfer-domain-to-cloudflare/)

适用：第 4 章。转入是把登记迁到新注册商，不是直接编辑某条 DNS 解析记录。此文列出的激活状态、授权码输入和可能的等待属于转入 Cloudflare 的流程，还列有不同后缀及注册商的例外。整理时分开解释换注册商、换托管和改记录；不以这一家服务的期限、验证界面替代所有注册商条款。

## 二、续费与大陆接入核验

### REG-01 · [ICANN：Expired Registration Recovery Policy §4](https://www.icann.org/en/contracted-parties/consensus-policies/expired-registration-recovery-policy/expired-registration-recovery-policy-21-02-2024-en)

适用：第 2 章。政策要求在通用顶级域登记时披露续费、可能另计的到期后续费、恢复费用。它说明为什么应在同一个注册商页面核对首年、续费与赎回条款，不提供跨平台注册报价，也不适合直接套给所有国家和地区后缀。整理稿不维护首年价格排行，不把自动续费当成付款成功保证。

### ICP-01 · [《互联网信息服务管理办法》（重庆市通信管理局转载修订文本）](https://cqca.miit.gov.cn/zwgk/zcwj/flfg/art/2026/art_3aa3d50dbe1648fda74aeab4f39b2db1.html)

适用：第 3、7 章。第四条区分经营性互联网信息服务许可与非经营性互联网信息服务备案；第五条提示部分事项有前置审核。它可支撑对两类制度的入门区分，不能替代针对特定主体、服务内容和经营模式的判断。正文把手续判断与网站是否实际能打开分别解释，复杂情形引导向主管部门和实际接入方核对。

### ICP-02 · [工信部：非经营性互联网信息服务核准办事指南](https://ythzxfw.miit.gov.cn/bssx/alx/dxhhlw/art/2025/art_88c400fc83904008bcf5b11bc08ec18f.html)

适用：第 3、7 章。指南说明通过接入服务企业侧系统申请，按要求提交信息并进行真实性核验。主管部门的办理时限有材料已收到且齐全等条件，不包含读者准备材料、服务商初审和补正的全部时间。整理时把材料准备、接入方核验与主管部门审核分开，避免承诺几天一定办完。

### ICP-03 · [工信部：关于规范互联网信息服务使用域名的通知](https://tjca.miit.gov.cn/zwgk/zcwj/wjfb/art/2020/art_b9bbca535c9b42c283879be216796fcd.html)

适用：第 2、3 章。通知要求按规定注册互联网信息服务使用的域名，提出个人与单位所用域名的注册者身份条件，并明确接入方需要查验真实身份信息。用来说明域名实名不是ICP备案本身，也不能与隐私隐藏混为一谈；材料展示到核对项即可，具体个人或单位情形以当时适用要求为准。

### ICP-04 · [阿里云：ICP备案域名准备与检查](https://help.aliyun.com/zh/icp-filing/basic-icp-service/user-guide/prepare-and-check-the-domain-name)

适用：第 2、3、7 章。该接入方列出后缀、注册商批复、实名与有效期核验项，并链接工信部的现行查询入口。页面所列有效期为距到期大于 30 天、部分省份更长，不支持原笔记把大于 45 天当统一条件。域名后缀和具体材料改为逐次查验，不把旧示例当永久名单，也不把平台细节外推全国。

### ICP-05 · [阿里云：使用 CDN 加速域名的备案要求](https://help.aliyun.com/zh/icp-filing/basic-icp-service/product-overview/use-alibaba-cloud-cdn)

适用：第 3、6、7 章。文档区分源站域名和加速域名，并列出中国内地或全球加速的备案核验。它表明至少这一类产品的接入不能只看源站是否在境外，还需要看实际服务区域与配置域名。正文据此改成一般性的核对问题，不推断其他供应商全部执行同一条件。

### ICP-06 · [Cloudflare：China Network 接入要求](https://developers.cloudflare.com/china-network/get-started/)

适用：第 3、6、7 章。官方将 China Network 描述为需另行开通的特定产品，文档要求接入主域提供有效备案或许可，并列出合作方审核。它可用来纠正全球版、Tunnel 与中国网络产品混为一谈的说法，不用于推断用户目前的服务是否合规，也不介绍绕过核验的操作。

## 三、HTTPS、隧道与公开边界

### WEB-01 · [Caddy：Automatic HTTPS](https://caddyserver.com/docs/automatic-https)

适用：第 5、6 章。官方区分公网名字和本地 HTTPS，并给出公网站点所需的域名记录、可访问端口与持久化存储等条件。不同 ACME 挑战依赖的外部可达性不同；DNS 挑战要能写入用于验证的 TXT，取得证书本身不证明访客已经能接通站点。保留原有反代示例，不承诺“一键”适用所有环境。

### WEB-02 · [Certbot：用户手册](https://eff-certbot.readthedocs.io/en/stable/using.html)

适用：第 5 章。续期命令返回成功可能意味着没有任何证书需要更新；只想在确实成功续期后处理服务，应看 deploy hook 的语义。手工验证配合自动化认证脚本与完全手动填 DNS 记录也有区别，不能把 DNS 厂商插件说成唯一自动化途径。操作系统、插件版本与安装来源仍以实际环境为准。

### WEB-03 · [Cloudflare：Tunnel 概览](https://developers.cloudflare.com/tunnel/)

适用：第 6 章。`cloudflared` 主动建立到 Cloudflare 的连接，因此源站不必拥有可直接入站的公网 IP。发布的主机名和访问策略仍决定外部用户能否访问。整理应区分源站不用开入站端口与应用是否向互联网公开，不把前者写成天然免认证，也不许诺各网络的连通性。

### WEB-04 · [frp：通过自定义域名访问内网 Web 服务](https://gofrp.org/zh-cn/docs/examples/vhost-http/)

适用：第 6 章。官方例子用 HTTP 代理和虚拟主机按域名组织流量，说明 `frps` 的 HTTPS 代理本身不会在服务端做 TLS 终止。笔记已有的“VPS 上由 Caddy 终止 TLS”属于另一层的部署组合，可保留并在示意图指出每段职责；本轮未实测端口、容器映射或转发配置。

### WEB-05 · [Tailscale：Funnel](https://tailscale.com/docs/features/tailscale-funnel)

适用：第 6 章。Funnel 面向公共互联网，而 Serve 面向 tailnet 内设备；Funnel 支持的是 tailnet 自己的 `ts.net` 名称，入口端口和带宽还有产品限制。这个区别直接影响选型：自定义域名必需时不能把 Funnel 当同等替代，只想给自己或团队使用时更不应默认开公网入口。

## 可执行的修正与未核实项

1. **与原文不一致的可修正项**：阿里云现行帮助不支持把“过期前 45 天”说成统一备案要求；`dig +trace` 不是已配置递归器内部的日志；证书续期验证应区分“执行成功”和“实际续期”；Funnel 不是自定义域名或仅限成员访问的直接方案。
2. **限制外推**：国内外源站、CDN 加速区域和具体接入条件必须分开确认；不判定某个后缀永久可用或不可用。工信部查询入口本轮未做逐后缀、逐注册商核验。
3. **未实测**：未登录服务商控制台，未在公网发布服务，未签发证书，也未在指定网络测连通性。不引用社区体验来承诺可用性，不更新实时价格、审核天数、套餐限额或版本矩阵。
