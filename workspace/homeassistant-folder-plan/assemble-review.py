from pathlib import Path
from hashlib import sha256
import re,json,subprocess
r=Path('/Users/zhqznc/Documents/项目')
w=r/'workspace/homeassistant-folder-plan'
c=w/'consolidation'
prev=r/'workspace/homeassistant-consolidation/consolidation'
state=r/'workspace/workflow-runs/import-homeassistant-folder-plan.workflow.md'
plan=json.loads((c/'groups.json').read_text())['groups']
old=json.loads((prev/'groups.json').read_text())['groups']
prevmap={}
for g in old:
    bundle=json.loads((prev/g['id']/'sources.json').read_text())
    assert (prev/g['id']/'approval.json').is_file()
    bypath={row['path']:row for row in bundle['sources']}
    for s in g['sources']:
        prevmap[s['path']]=(bypath[s['path']],g['id'],s['sha256'])
artifacts={int(x):y.strip()+'\n' for x,y in re.findall(r'<!-- group:(\d+) -->\s*(.*?)(?=<!-- group:|\Z)', (w/'editorial-sections.md').read_text(),re.S)}
assert set(artifacts)==set(range(4,16))
def getdraft(i):
    return (c/plan[i-1]['id']/'merge_draft.md').read_text()
def heading(s):
    return next(ln[3:] for ln in s.splitlines() if ln.startswith('## '))
def op(args,file=None):
    a=subprocess.run(['npm','run','--silent',*args],cwd=r,capture_output=True,text=True)
    if file: file.write_text(a.stdout+a.stderr)
    assert a.returncode==0,(args,a.stdout,a.stderr)
    return a.stdout
do={
 4:'把备份、目标能力、切换与验收连起来；在历史社区镜像与正式安装之间保留信任边界，不复用旧源与脚本。',
 5:'复核 HAOS 与 Container 状态、日志、配置校验、重启的不同影响层级；Apps 名称与命令按实例确定。',
 6:'把配置、应用数据、备份密钥与回退点逐项对照；移除旧文固定升级步调与无损降级假设。',
 7:'按网络、管理层、Core、数据分流排障；合并案例和原截图；不在唯一副本修数据库或公开诊断端口。',
 8:'HACS 按平台区分安装、持久化和授权；历史镜像配置及更新报告不进入正文。',
 9:'区分 Apps/独立服务与集成；保留网络地址、认证、持久化与端口最小化，未复制旧大段 Compose。',
 10:'修订报告仅留历史；不把当年的镜像域名、命令或速度做推荐。',
 11:'针对温度传感器融合开发环境、manifest、配置流、稳定 ID、异常/授权与本地化边界。',
 12:'保留共享刷新、实体稳定性、pytest 和分发；改动以测试实例验证，不假设已通过版本实测或收录。',
 13:'流程图收敛为部署→设备→规则→AI；独立验收基础镜像、客户授权、版本与交付。',
 14:'用品类型号/区服、授权与掉线检查取代过期品牌成功率；保留低影响自动化和手动接管边界。',
 15:'把厂商示例收敛成服务端控制、白名单、参数检查、状态回读与失败回退；未验证外部型号、模型或成本。',
 16:'原位 MOC 的客户链接与 Inbox 保留。HAOS、Docker 安装细节已进主篇，不再并列挂两个专题索引。',
}
original_texts={}
for group in plan:
    for s in group['sources']:
        p=Path(s['path']); raw=p.read_bytes()
        assert sha256(raw).hexdigest()==s['sha256'],p
        original_texts[str(p)]=raw.decode('utf-8-sig')
        assert s['sha256']==prevmap[str(p)][2] or p.name in {
            'Home Assistant 三种部署方式对比与选型.md','Home Assistant ha 命令使用.md','HA集成开发指南.md',
            '基于 Home Assistant 的跨品牌 AI 智能家居一键部署系统.md','Home Assistant MOC.md'}
assert len(original_texts)==64
moc_path=plan[15]['sources'][0]['path']
base_moc=original_texts[moc_path]
moc='\n'.join(x for x in base_moc.splitlines() if 'HAOS 原教程' not in x)+'\n'
assert '客户项目' in moc and '## Inbox' in moc
moc=moc.replace('## 部署指南','## 部署与运维').replace('选 HAOS 或 Container，完成第一次登录。','完成选型、安装、首次登录与迁移。').replace('CLI、HACS、备份恢复和故障表。','查命令、备份恢复、HACS 和常见故障。')
for i in range(4,17):
    group=plan[i-1]
    gid=group['id']
    path=c/gid
    if (path/'approval.json').exists():
        continue
    if not path.exists():
        op(['knowledge:group','--','--project',w.name,'--prepare',gid])
    target=path/'merge_draft.md'
    if i==16:
        draft=moc
    else:
        sect=artifacts[i]
        title=heading(sect)
        draft=f'---\ntitle: "{title}"\ntags:\n  - 智能家居/HomeAssistant\ncreated: 2026-12-25\nupdated: 2026-12-25\ntype: study-note\n---\n\n# {title}\n\n'+sect.split('\n',1)[1].lstrip()
    target.write_text(draft)
    sources=path/'sources.json'
    m=json.loads(sources.read_text())
    historic={'update_plan.md','update_report.md'}
    for row in m['sources']:
        oldrow,pid,digest=prevmap[row['path']]
        names=Path(row['path']).name
        if i==16:
            row.update(action='keep',unique='保留原 MOC 与客户项目、Inbox；四篇主笔记承担导航，原专题索引仍在库中未移动。')
        elif names in historic:
            row.update(action='keep',unique='历史修订范围与当时风险只留档，不将具体站点、命令和验证日期变为教程建议。')
        else:
            row.update(action='supplement' if oldrow['action'] in ('keep','link') else oldrow['action'],unique=oldrow['unique']+'；去向：'+heading(artifacts[i])+'。')
    priorids={prevmap[row['path']][1] for row in m['sources']}
    history='；'.join(sorted({json.loads((prev/pid/'sources.json').read_text())['conflicts'] for pid in priorids}))
    m['conflicts']=do[i]+' 前序逐稿核对：'+history+'。本轮不重新验证版本，不申请正式归档，原文留在原处。'
    sources.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
    common=['knowledge:check','--','--project',w.name,'--state',str(state),'--group',gid]
    op(['note:check','--',str(target)],path/'note-check.md')
    op([*common,'--diff'],path/'diff-check.json')
    approve=op([*common,'--auto-review','--reason',do[i]])
    result=json.loads(approve)['groups'][0]
    assert result['auto_reviewed'] and not result['errors']
    print(f'{i:02} {gid} 自检通过',flush=True)
    with (w/'03_batch_log.md').open('a') as f:
        f.write(f'\n## 整合组 {i:02} · {gid}\n\n- 草稿：consolidation/{gid}/merge_draft.md\n- {do[i]}逐来源映射、版本差异和自动复核保存在组目录。\n')
