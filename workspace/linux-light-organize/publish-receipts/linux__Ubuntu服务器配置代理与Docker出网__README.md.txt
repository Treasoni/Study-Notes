=== PREVIEW ===
diff --git "a/Users/zhqznc/Documents/\351\241\271\347\233\256/linux/Ubuntu\346\234\215\345\212\241\345\231\250\351\205\215\347\275\256\344\273\243\347\220\206\344\270\216Docker\345\207\272\347\275\221/README.md" b/-
index a82d735e..00000000 100644
--- "a/Users/zhqznc/Documents/\351\241\271\347\233\256/linux/Ubuntu\346\234\215\345\212\241\345\231\250\351\205\215\347\275\256\344\273\243\347\220\206\344\270\216Docker\345\207\272\347\275\221/README.md"
+++ b/-
@@ -20,12 +20,12 @@ source_project: ubuntu-server-proxy-docker
 
 ## 目录
 
-- [[01_总览与方案选型]] — 方案选型：为什么服务器端用 mihomo + 显式代理
-- [[02_安装mihomo内核]] — 下载安装 mihomo 二进制，并用 systemd 守护
-- [[03_配置config.yaml]] — 入站端口、订阅导入、节点分组与最小配置
-- [[04_系统级代理接管]] — 环境变量 / apt / git，让系统命令走代理
-- [[05_Docker走代理]] — daemon 拉镜像与容器内应用出网两条路径
-- [[06_验证清单与常见坑]] — 端到端验证清单与常见坑速查表
+- [[linux/Ubuntu服务器配置代理与Docker出网/01_总览与方案选型|01_总览与方案选型]] — 方案选型：为什么服务器端用 mihomo + 显式代理
+- [[linux/Ubuntu服务器配置代理与Docker出网/02_安装mihomo内核|02_安装mihomo内核]] — 下载安装 mihomo 二进制，并用 systemd 守护
+- [[linux/Ubuntu服务器配置代理与Docker出网/03_配置config.yaml|03_配置config.yaml]] — 入站端口、订阅导入、节点分组与最小配置
+- [[linux/Ubuntu服务器配置代理与Docker出网/04_系统级代理接管|04_系统级代理接管]] — 环境变量 / apt / git，让系统命令走代理
+- [[linux/Ubuntu服务器配置代理与Docker出网/05_Docker走代理|05_Docker走代理]] — daemon 拉镜像与容器内应用出网两条路径
+- [[linux/Ubuntu服务器配置代理与Docker出网/06_验证清单与常见坑|06_验证清单与常见坑]] — 端到端验证清单与常见坑速查表
 
 ## 学习路径
 
@@ -37,10 +37,10 @@ source_project: ubuntu-server-proxy-docker
 
 ## 相关笔记
 
-- [[linux MOC]]
-- [[docker/docker进行代理]]
-- [[docker/镜像加速器vs代理-概念对比]]
-- [[外网如何使用代理进行翻墙]]
+- [[linux/linux MOC|linux MOC]]
+- [[docker/docker进行代理|docker进行代理]]
+- [[docker/镜像加速器vs代理-概念对比|镜像加速器vs代理-概念对比]]
+- [[外网如何使用代理进行翻墙|外网如何使用代理进行翻墙]]
 - [[linux/GitHub 国内网络连接超时解决方案/README|GitHub 国内网络连接超时解决方案]]
 
 ## 笔记信息
仅预览，尚未发布。确认草稿与目标后使用 --confirm 26c71e67a5937d978da99588ee47a0345c725619311a75d968678d0d5fdbeea4
另行确认覆盖原文后追加 --replace b33cdbff350fa42ea72c65ef16d973d30ac3ae299d9be3f065e83bc41f8ac328

=== PUBLISH rc=0 ===
原文备份 /Users/zhqznc/Documents/项目/workspace/linux-light-organize/updated/linux/Ubuntu服务器配置代理与Docker出网/.study-backups/b33cdbff350fa42ea72c65ef16d973d30ac3ae299d9be3f065e83bc41f8ac328.md
已发布 /Users/zhqznc/Documents/项目/linux/Ubuntu服务器配置代理与Docker出网/README.md

