from pathlib import Path
import subprocess,re,json,sys
ROOT=Path('/Users/zhqznc/Documents/项目')
P=ROOT/'workspace/linux-light-organize'
UPD=P/'updated'; ORIG=P/'original'
RECEIPTS=P/'publish-receipts'; RECEIPTS.mkdir(exist_ok=True)
VAULT=str(ROOT)
# order: standalone + series chapters first, indexes/MOC last
allrels=sorted(str(f.relative_to(UPD)) for f in UPD.rglob('*.md'))
last={'linux/linux MOC.md','linux/linux常用命令/Linux 常用命令速查索引.md','linux/Linux网络信息获取与概念/_index.md'}
rels=[r for r in allrels if r not in last]+sorted(last)
log=[]
for i,rel in enumerate(rels,1):
    draft=str(UPD/rel); target=rel; baseline=str(ORIG/rel)
    base=['npm','run','--silent','note:publish','--',draft,'--to',target,'--baseline',baseline,'--vault',VAULT]
    if rel=='linux/Ubuntu Server SSH 配置指南.md':
        base.append('--allow-missing')
    p=subprocess.run(base,capture_output=True,text=True,cwd=ROOT)
    prev=p.stdout+p.stderr
    if p.returncode!=0:
        print('PREVIEW FAIL',rel); print(prev[-2000:]); sys.exit(1)
    m1=re.search(r'--confirm\s+([0-9a-f]{64})',prev)
    m2=re.search(r'--replace\s+([0-9a-f]{64})',prev)
    if not (m1 and m2):
        print('NO CODES',rel); print(prev[-1000:]); sys.exit(1)
    confirm,replace=m1.group(1),m2.group(1)
    cmd=base+['--confirm',confirm,'--replace',replace]
    p2=subprocess.run(cmd,capture_output=True,text=True,cwd=ROOT)
    out=p2.stdout+p2.stderr
    (RECEIPTS/(rel.replace('/','__')+'.txt')).write_text(
        f"=== PREVIEW ===\n{prev}\n=== PUBLISH rc={p2.returncode} ===\n{out}\n",encoding='utf-8')
    if p2.returncode!=0:
        print('PUBLISH FAIL',rel); print(out[-2000:]); sys.exit(1)
    log.append({'file':rel,'confirm':confirm,'replace':replace,'ok':True})
    print(f'[{i}/{len(rels)}] OK {rel}')
(P/'publish-log.json').write_text(json.dumps(log,ensure_ascii=False,indent=2),encoding='utf-8')
print('ALL DONE',len(log))
