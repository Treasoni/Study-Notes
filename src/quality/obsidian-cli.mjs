import { execFileSync } from 'node:child_process'
import { realpathSync } from 'node:fs'
import { basename, resolve, relative } from 'node:path'
import { setTimeout as wait } from 'node:timers/promises'

export const cliName = process.platform==='win32'?'Obsidian.com':'obsidian'
export function vaultCLI(root,invoke=(...args)=>execFileSync(cliName,args,
  {timeout:15000,encoding:'utf8',stdio:['ignore','pipe','pipe'],maxBuffer:8*1024*1024,windowsHide:true}),vault=basename(root)) {
  const cli = (...args)=>{
    const output=invoke('vault='+vault,...args).trim()
    if (/^error[: ]/im.test(output)) throw Error('Obsidian 命令失败')
    return output
  }
  const verify = ()=>{
    const path=cli('vault','info=path')
    if (!path || relative(realpathSync(resolve(path)),root)!=='') throw Error('测试库不匹配')
  }
  const count = selector=>Number(cli('dev:dom','selector=.workspace-leaf.mod-active .markdown-reading-view'+selector,'total'))
  const active = name=>cli('file').split(/\r?\n/).some(line=>/^path\s+/.test(line) &&
    line.replace(/^path\s+/,'').replaceAll('\\','/')===name)
  async function open(name) {
    verify()
    cli('open','path='+name,'newtab')
    for (let i=0;i<15 && !active(name);i++) await wait(200)
    if (!active(name)) throw Error('无法打开测试样本')
    if (!(count('')>0)) cli('command','id=markdown:toggle-preview')
    await wait(650)
    if (!active(name) || !(count('')>0)) throw Error('未进入样本阅读视图')
  }
  return {verify,open,active,count,cli}
}
