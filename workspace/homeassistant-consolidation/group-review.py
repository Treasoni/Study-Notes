from pathlib import Path
import collections, csv, json, re, subprocess, sys

w,s=map(Path,sys.argv[1:])
root=w/'consolidation'
groups=json.loads((root/'groups.json').read_text())['groups']
topics=json.loads((w/'group-topics.json').read_text())
sections=re.split(r'(?m)^<!-- group:\d{2} -->\n',(w/'editorial-sections.md').read_text())[1:]
ids={d['relative_path']:int(d['id'][1:]) for d in csv.DictReader((w/'inventory.csv').open())}
data="""旧 MOC、客户链接与 Inbox 仅留原位；未访问客户目录
原汇总的三路学习顺序改为两个受支持选项
四层分工压成设备、集成、HA 实体和规则/AI，部署选型前移
预建镜像与分发分层保留，回退地址和历史测速仅留原文
安装脚本保留原文；交付前提、复用配置与密钥分离保留
只保留浏览器引导兜底；私有接口示例不推广
国产品牌矩阵保留作待验证清单；不搬旧星标、授权绕路或型号承诺
保留实体映射、工具白名单、限幅及真实状态复核；模型版本和延迟留原文
packages、Blueprint 分别定位，保留门磁触发和手动覆盖的实践路径
客户差异分离、镜像版本维护、成本与时效性风险留在项目指南
拆出导入、引导、接设备三个验收点，原 Mermaid 图留在原文
原项目索引作为完整案例历史入口，零基础路径改为先手动接一台设备
原架构和客厅灯示例提炼成数据流与受限工具；图表原地保留
保留无 Supervisor、无 Apps 边界，由选型表和 Container 章节承接
持久化挂载和隐藏目录复用，Docker run 不再重复提供
保留 Compose、host/bridge、设备稳定路径与 Bluetooth/D-Bus 区别
官方 Container 安装方法保留为文档入口；手工复制、下载回退命令留档
下载、重启、添加、授权两段排障保留；旧常用仓库目录留原文
stable 浮动标签与 GHCR 镜像区别保留，旧测速和具体 tag 不作为建议
配置校验、先备份、结构迁移风险、兼容镜像恢复保留
保留独立 MQTT/Node-RED 替代；不照搬特定 HAOS App 镜像和匿名配置
保留 URL、令牌、host/bridge 通信边界；第三方 CLI 细节留档
Docker 原九章索引保留用于历史导航，日常入口收为部署与运维
Docker HACS 旧安装路径时效核对只作历史依据
Docker HACS 旧修订来源和未处理风险保留于报告
保留 CLI 与平台身份，旧 Supervised 的终端入口不再面向新手
保留高频核心配置检查/日志、Supervisor 核心区分与安全模式概念
只读主机日志保留，网络/设备/重启危险操作原位查阅
保留先观测诊断任务和健康状态，去掉重置队列的默认建议
保留备份范围、加密密钥、恢复覆盖和离机副本
保留分步升级和版本核验，固定升级顺序改成阅读前置条件
保留 command not found 和任务冲突的定位，不用强制重启做首选
将全表压成高频表；CLI 参数、别名与旧组使用本机帮助复核
原 CLI 总目录继续保留，常用任务不再逐章列入口
保留自定义集成是什么及最小成品目标
保留 Dev Container 测试环境与官方开发流程，不复制旧脚手架命令
保留 domain、manifest、依赖与目录；YAML 接入放到旧文深读
保留表单、先验证、唯一 ID、options 和重新认证
保留平台转发、实体稳定 ID、设备归组和从缓存读
保留 coordinator 首刷、失败异常、runtime_data 和多实体共享
保留验证清单、模拟设备与测试实例；旧 fixture 代码留原文
保留 HACS 发布结构和双检查；不承诺收录
保留阻塞 I/O、日志隐私和卸载清理
旧开发九章版作为深入代码的查阅入口
绪论中 HAOS 和 App 概念并入路线 A，国内网络问题归运维
保留 SSD、有线、目标盘、UEFI 和选镜像要点
保留四类平台共性、实体/VM 两种路径，厂商控制器细节仅参考原文
留三层下载的判断方法；不复制修改宿主内部文件的步骤
留第三方发行信任、来源条件、可回退要求，过期版本只作历史
将双路线争论收成官方默认、社区仅隔离评估和有恢复预案
保留离机备份、存储介质与恢复关键点；云备份插件不设为前置
保留 IP、端口、时间网络数据库定位；截图和数据库修复仅留原件
官方 Get HACS 与重启配置合并，第三方极速版不推荐
换源旧计划保留历史，现状以下载分层与来源核验为准
旧报告保留其变更理由、资料日期与未处理风险
原 HAOS 总目录仍可按机型追溯，不重复正文
区分旧三路部署对比与当前官方支持口径
管理完整度、宿主掌控和维护责任压成选择表
保留虚拟磁盘、UEFI、桥接网络与 USB 直通核心
保留 Compose、宿主网络与持久目录，更新内容移到运维
保留安装历史和退役依据，不再推荐 Supervised
保留「省心/独占」和「已有 Docker」两条决策，旧第三路线退役
保留备份、跨环境依赖重查和避免双实例重复执行
保留 Compose 验收与 VM 安装共性，不把社区一键脚本当默认""".splitlines()
assert len(data)==len(ids)==64
conflicts=[
 '旧三路口径保留作历史，官方支持以 2025.12 发布说明为准；MOC 外部项目未纳入。',
 '平台、启动控制器和资源需求随硬件而异。先参照目标平台，不统一承诺最低配置。',
 '官方参考模板含特权/D-Bus；精简示例无蓝牙与设备直通需求，按需增权限，未在真实宿主运行。',
 '旧文社区镜像及镜像地址不当作官方路径；无法保证速度、版本、兼容性。',
 '官方新版 CLI 文档采用 ha apps；设备 CLI 版本与界面名称可能不同，按本机帮助。',
 '不沿用固定升级顺序。备份与兼容数据同时准备，未进行实际恢复。',
 '故障码和端口因环境而异；原截图留原位，数据恢复不在唯一副本测试。',
 'HACS 下载与授权分开；不延续旧镜像测速、代理与授权可用性结论。',
 'Add-ons 新名 Apps；独立容器不是 Supervisor App，命名和运行依赖不能照搬。',
 '历史报告本次未重新实测，不覆盖，也不扩展到目录外。',
 '区分 Core 仓库和自定义集成的加载、构建和发布流程，代码仅用于测试。',
 'API 和校验要求可随版本演进，错误语义按目标环境验证。',
 '预建镜像只是交付前置，不承诺现场时间。图示已转为简易数据流，原图留档。',
 '私有引导 API 和品牌兼容性不作当前承诺，不搬原脚本；基础流程先人工验收。',
 '模型与响应耗时没有复测，保留控制边界与真实状态复核，不固定厂商。',
]
def run(cmd, to=None):
 p=subprocess.run(['npm','run','--silent',*cmd],capture_output=True,text=True)
 if to is not None: to.write_text(p.stdout+p.stderr)
 if p.returncode: raise SystemExit(str(cmd)+'\n'+(p.stdout+p.stderr)[-2800:])
 return p.stdout

log=['# 逐组整合记录','','15 组编辑单元，均保留原文和附件；每组目录有草稿、逐篇来源、差异和工具审阅记录。','', '| 分组 | 问题 | 修改范围 | 对照差异 | 待留意 |','| --- | --- | --- | --- | --- |']
for i,(g,t,body,conflict) in enumerate(zip(groups,topics,sections,conflicts),1):
 gid=g['id']; folder=root/gid
 if (folder/'approval.json').exists(): continue
 if not folder.exists(): run(['knowledge:group','--','--project',w.name,'--prepare',gid])
 m=json.loads((folder/'sources.json').read_text())
 for d in m['sources']:
  n=ids[d['path']]
  action='keep' if n in [1,24,25,54,55] else 'link' if n in [2,12,23,34,44,56] else 'merge'
  d.update(action=action,unique=data[n-1])
 m['conflicts']=conflict
 (folder/'sources.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
 body=re.sub(r'^## .*?\n', '', body, count=1)
 (folder/'merge_draft.md').write_text(f'---\ntitle: "{t[1]}"\ntags: [HomeAssistant]\ncreated: 2026-12-25\nupdated: 2026-12-25\nstatus: draft\nsource_project: homeassistant\n---\n\n# {t[1]}\n\n'+body.strip()+'\n')
 run(['note:check','--',str(folder/'merge_draft.md'),'--report',str(folder/'note-check.md')])
 args=['knowledge:check','--','--project',w.name,'--state',str(s),'--group',gid]
 run([*args,'--diff'],folder/'diff-check.json')
 diff=(folder/'changes.diff').read_text()
 assert diff.strip()
 run([*args,'--auto-review','--reason','对照原文结构、版本与代码边界；逐篇标明独有内容去向；核对实际差异并检查草稿。'+conflict],folder/'review-check.json')
 print(i,gid,t[1],flush=True)
for g,t,conflict in zip(groups,topics,conflicts):
 gid=g['id']
 diff=(root/gid/'changes.diff').read_text().splitlines()
 plus=sum(x.startswith('+') and not x.startswith('+++') for x in diff)
 minus=sum(x.startswith('-') and not x.startswith('---') for x in diff)
 log.append(f'| `{gid}` | {t[1]} | {t[2]} | [草稿](consolidation/{gid}/merge_draft.md) · [差异](consolidation/{gid}/changes.diff)（+{plus}/-{minus}，比较多个来源） · [来源](consolidation/{gid}/sources.json) | {conflict} |')
(w/'03_batch_log.md').write_text('\n'.join(log)+'\n')
