"""Update one phase in memory. The caller serializes, rechecks and installs the result."""
from datetime import datetime
import json
import os
from pathlib import Path
import re
import subprocess
import sys

PENDING, ACTIVE, DONE, SKIPPED = "⬜ 未开始", "🔲 进行中", "✅ 已完成", "⏭️ 跳过"


def require(value, message):
    if not value:
        raise ValueError(message)


def field(raw, key):
    header = raw.partition("\n---")[0]
    line = re.search(r"^"+key+r":[ \t]*(.*)$",header,re.M)
    if not line:
        return ""
    value = line[1].strip()
    if value.startswith('"') and value.endswith('"'):
        return json.loads(value)
    return value.strip("'")


def change(path,text,args):
    require(len(args)>=2,"需要动作和阶段号")
    action,phase,*params = args
    automatic = action in ("review","recheck")
    action = {"review":"confirm","recheck":"reconfirm"}.get(action,action)
    require(action in ("start","confirm","complete","skip","mode","block","resume","reconfirm"),"unknown action")
    now = datetime.now()
    stamp = now.strftime("%Y-%m-%d %H:%M")
    if not text.startswith("---\n"):
        text = '---\nworkflow: unknown\nworkflow_version: 1\nmode: standard\nconfirmed_phases: ""\n---\n'+text
    header,sep,body = text.partition("\n---\n")
    require(sep,"状态文件头未闭合")
    get = lambda k: field(header,k)
    contains = lambda k,v: v in get(k).split(",")
    version = get("workflow_version") or "1"
    require(version in ("1","2"),"未知工作流版本")
    require(get("review_mode") in ("","auto","manual"),"未知审阅模式")
    auto = (version=="2" and get("review_mode")=="auto" and get("review_contract")=="1"
            and get("delivery_contract")=="1" and get("mode")!="migrate")
    if automatic:
        require(auto,"当前运行不允许自动审阅")
        if action=="confirm" and phase=="P6":
            require(len(params)==2 and params[1]=="workspace-only","外部发布必须经用户确认")
        if action=="confirm":
            require(not contains("confirmed_phases",phase),"不能自动替换已获用户确认的阶段")
    audit = "自动审阅记录" if automatic else "用户确认记录"
    markers = re.findall(r"^> \[(P\d+)\] (.*)$",body,re.M)
    phases = dict(markers)
    require(phase in phases and len(phases)==len(markers),"phase missing or duplicated")
    status = phases[phase]
    require(all(s.startswith((DONE,SKIPPED)) for p,s in markers if int(p[1:])<int(phase[1:])),
            "previous phase is not complete or skipped")
    blocked = get("current_status")=="blocked"
    if blocked and version=="2":
        require(action in ("resume","reconfirm"),"blocked，请用 resume 恢复阻塞阶段")
    if action=="resume":
        require(blocked and get("current_phase")==phase,"resume requires the current blocked phase")
    if version=="2":
        require(get("current_phase")==phase,"current phase mismatch")
    reason = (params[1:] if action in ("mode","reconfirm") else params) or [""]
    reason = reason[0]
    if action in ("confirm","skip","block","resume","mode","reconfirm"):
        require(reason.strip() and not re.search(r"[\r\n]",reason),"requires a non-empty reason on one line")
    require(status.startswith(PENDING if action=="start" else ACTIVE),"phase must be pending to start or in progress to update")

    def put(key,value,quote=True):
        nonlocal header
        line = key+": "+(json.dumps(value,ensure_ascii=False) if quote else value)
        header,n = re.subn("^"+key+":.*$",lambda _:line,header,flags=re.M)
        require(n<2,"duplicate state field "+key)
        if not n:
            header+="\n"+line

    def row(title,*cells,optional=False):
        nonlocal body
        pattern = r"(^## "+title+r"\n\n?\|[^\n]*\n\|[-:| ]+\|\n)"
        record = "| "+" | ".join(v.replace("|","/") for v in cells)+" |\n"
        body,n = re.subn(pattern,lambda m:m[1]+record,body,flags=re.M)
        require(n==1 or (optional and "## "+title not in body),"missing audit table: "+title)

    def recover(current,state,why=""):
        nonlocal body
        put("current_phase",current,False)
        put("current_status",state,False)
        put("blocked_reason",why)
        label = "完成" if current=="done" else "阶段 "+current[1:]
        body = re.sub(r"^> 当前阶段：.*$","> 当前阶段："+label,body,flags=re.M)

    def mark(value):
        nonlocal body
        body = re.sub(r"^> \["+phase+r"\] .*$","> ["+phase+"] "+value,body,flags=re.M)

    reviewed = auto and contains("auto_reviewed_phases",phase)
    if action=="complete":
        require(contains("confirmed_phases",phase) or reviewed,"phase requires recorded user confirmation or automatic review before completion")
    approval = snapshot = ""
    strict = get("review_contract")=="1"
    if action=="reconfirm":
        require(strict and version=="2" and len(params)==2 and not re.search(r"[\r\n]",params[0]),
                "reconfirm 需要章节文件名和确认说明")
    if version=="2" and (action in ("confirm","complete","resume","reconfirm") or
                         (strict and action=="skip")):
        check_action = "review" if automatic and action=="confirm" else action
        cmd = [os.getenv("STUDY_NODE","node"),Path(__file__).with_name("check.mjs"),path,phase,check_action]
        if action=="reconfirm":
            cmd.append(params[0])
        elif action=="confirm" and phase=="P6" and len(params)>1:
            cmd.append(params[1])
        result = subprocess.run(cmd,stdout=subprocess.PIPE,text=True,encoding="utf-8")
        if result.returncode:
            sys.exit(result.returncode)
        approval,_,snapshot = result.stdout.strip().rpartition(" ")
        require(re.fullmatch("[a-f0-9]{64}",snapshot),"阶段校验未返回摘要")

    put("last_updated",now.date().isoformat())
    if action=="start":
        mark(ACTIVE)
        recover(phase,"in_progress")
    elif action=="confirm":
        phases_key = "auto_reviewed_phases" if automatic else "confirmed_phases"
        snapshot_key = "reviewed_snapshot" if automatic else "confirmed_snapshot"
        if contains(phases_key,phase):
            require(snapshot and get(snapshot_key)!=snapshot,"phase is already confirmed or reviewed")
        else:
            put(phases_key,",".join(filter(None,[get(phases_key),phase])))
        if reviewed and not automatic:
            put("auto_reviewed_phases",",".join(p for p in get("auto_reviewed_phases").split(",") if p!=phase))
        if snapshot:
            put(snapshot_key,snapshot)
        if approval:
            if get("workflow_id")!="learning-note-flow":
                key = {"P1":"approved_inventory","P2":"approved_plan"}.get(phase,"approved_results_"+phase.lower())
                put(key,approval)
            elif phase=="P4":
                put("approved_chapters",approval)
            elif phase=="P6":
                decision, draft = approval.split(":")
                put("approved_publication",decision)
                put("published_draft",draft)
                reason+=" ("+decision+")"
            else:
                sample, _, outline = approval.partition(":")
                put("approved_sample",sample)
                if outline:
                    put("approved_outline",outline)
        row(audit,phase,reason,stamp)
    elif action=="reconfirm":
        put("approved_chapters",approval)
        if phase=="P6":
            put("approved_publication","")
            put("published_draft","")
        put("confirmed_snapshot","")
        put("confirmed_phases",",".join(p for p in get("confirmed_phases").split(",") if p!=phase))
        if auto:
            put("reviewed_snapshot","")
            put("auto_reviewed_phases",",".join(p for p in get("auto_reviewed_phases").split(",") if p!=phase))
        row(audit,phase,"重新核对章节 "+params[0]+" "+reason,stamp)
    elif action in ("complete","skip"):
        if action=="skip":
            require(contains("skippable_phases",phase) or
                    (get("mode")=="freeform" and contains("mode_dependent_skips",phase)),
                    "phase is not skippable in the current workflow mode")
            row("跳过记录",phase,"按自动模式跳过" if auto else "user approved skip",reason,stamp)
            row("异常记录",stamp,phase,"跳过阶段："+reason,"继续推进到下一未完成阶段",optional=True)
        mark(DONE if action=="complete" else SKIPPED)
        following = next((p for p,s in markers if int(p[1:])>int(phase[1:]) and s.startswith(PENDING)),None)
        recover(following or "done","ready" if following else "complete")
    elif action=="mode":
        require(phase==get("mode_change_phase"),"wrong mode change phase")
        require(params[0] and contains("allowed_modes",params[0]),"unsupported mode")
        row("方向调整记录",stamp,get("mode"),params[0],reason,optional=True)
        put("mode",params[0],False)
        if params[0]=="migrate" and get("review_mode"):
            require(not reviewed,"请在审阅 P0 前选择迁移模式")
            put("review_mode","manual",False)
    elif action=="block":
        recover(phase,"blocked",reason)
        row("异常记录",stamp,phase,"阻塞："+reason,"停在当前阶段，等待用户确认或补充资料",optional=True)
    else:
        row("异常记录",stamp,phase,"恢复阶段："+get("blocked_reason"),reason,optional=True)
        recover(phase,"in_progress")
    return header+sep+body
