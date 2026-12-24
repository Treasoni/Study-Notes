import { vaultCLI } from './obsidian-cli.mjs'
import { randomUUID } from 'node:crypto'
import { join } from 'node:path'
import { existsSync, realpathSync, readFileSync, unlinkSync, writeFileSync, lstatSync } from 'node:fs'

// Only an explicitly selected scratch vault is touched. Never use the last active vault.
export async function preview(text, folder, screenshot, invoke) {
  const name = 'study-preview-' + randomUUID() + '.md'
  let file, created
  try {
    const root = realpathSync(folder)
    if (!existsSync(join(root,'.obsidian'))) throw Error('请指定已注册的 Obsidian 测试库')
    const client = vaultCLI(root,invoke)
    client.verify()
    if (lstatSync(screenshot,{throwIfNoEntry:false})) throw Error('截图路径已存在')
    writeFileSync(join(root,name),text,{flag:'wx'})
    file = join(root,name)
    created = lstatSync(file,{bigint:true})
    await client.open(name)
    client.verify()
    if (!client.active(name)) throw Error('当前标签已改变，停止截图')
    client.cli('dev:screenshot','path='+screenshot)
    if (readFileSync(screenshot).subarray(0,8).toString('hex') !== '89504e470d0a1a0a') throw Error('截图无效')
    return '已打开阅读视图并截屏，需人工核对 ' + screenshot
  } catch (error) {
    return '未完成真实渲染验证：' + error.message.split('\n')[0]
  } finally {
    const info = created && lstatSync(file,{bigint:true,throwIfNoEntry:false})
    if (info?.isFile() && info.dev===created.dev && info.ino===created.ino &&
        info.mtimeNs===created.mtimeNs && readFileSync(file,'utf8')===text) unlinkSync(file)
  }
}
