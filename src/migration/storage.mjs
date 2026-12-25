import fs from 'node:fs'
import { basename, dirname, isAbsolute, join, relative, resolve, sep } from 'node:path'
import { createHash, randomUUID } from 'node:crypto'

export function ensure(value, message) {
  if (!value) throw Error(message)
}
export const stat = file => fs.lstatSync(file, {throwIfNoEntry:false})
export const sha = data => createHash('sha256').update(data).digest('hex')
export const identity = info => info.dev + ':' + info.ino
export const json = value => JSON.stringify(value,null,2)+'\n'
export const key = value => value.normalize('NFC').toLowerCase()
export function portableName(name) {
  return Boolean(name) && !/[\x00-\x1f<>:"/\\|?*]|[ .]$/.test(name) &&
    !/^(?:aux|prn|con|nul|conin\$|conout\$|(?:com|lpt)[0-9¹²³])(?:\.|$)/i.test(name)
}

export function requireLinks(folder) {
  let dir
  try {
    dir=fs.mkdtempSync(join(folder,'.study-probe-'))
    fs.writeFileSync(join(dir,'probe'),'',{flag:'wx'})
    fs.linkSync(join(dir,'probe'),join(dir,'link'))
  } catch (err) {
    throw Error('无法创建硬链接，请选择可写且支持硬链接的本地目录 '+folder+' ('+err.code+')')
  } finally {
    if (dir) {
      for (const name of ['link','probe']) if (stat(join(dir,name))) fs.unlinkSync(join(dir,name))
      fs.rmdirSync(dir)
    }
  }
}

export function within(dir, file) {
  const part = relative(key(dir), key(file))
  return part !== '..' && !part.startsWith('..'+sep) && !isAbsolute(part)
}

// Resolve system aliases (e.g. /tmp on macOS) once, before recording roots.
// Never follow a link inside a recorded source, destination or journal.
export function absolute(name) {
  const path = resolve(name)
  const info = stat(path)
  ensure(!info?.isSymbolicLink(), '路径不能指向符号链接 '+path)
  if (!info && dirname(path)===path) throw Error('根目录不可用 '+path)
  if (process.platform==='win32') {
    for (let parent=dirname(path);parent!==dirname(parent);parent=dirname(parent))
      ensure(!stat(parent)?.isSymbolicLink(),'目录不能经过链接或目录联接 '+parent)
  }
  return info ? fs.realpathSync(path) : join(absolute(dirname(path)),basename(path))
}
export function child(root, name) {
  ensure(typeof name==='string' && !/[\\\x00-\x1f]/.test(name) &&
    name.split('/').every(p=>p && p!=='.' && p!=='..'), '不安全的相对路径 '+name)
  let path = root
  ensure(!stat(root)?.isSymbolicLink(), '根目录已被替换 '+root)
  for (const part of name.split('/')) {
    path = join(path,part)
    ensure(!stat(path)?.isSymbolicLink(), '路径包含符号链接 '+path)
  }
  return path
}
export function digest(file) {
  ensure(stat(file)?.isFile(), '文件不存在或已被替换 '+file)
  const hash = createHash('sha256')
  const fd = fs.openSync(file,fs.constants.O_RDONLY | (fs.constants.O_NOFOLLOW??0))
  try {
    const buf = Buffer.allocUnsafe(128*1024)
    let n
    while ((n=fs.readSync(fd,buf))>0) hash.update(buf.subarray(0,n))
    return hash.digest('hex')
  } finally { fs.closeSync(fd) }
}
export function save(file, data) {
  const temp = file+'.'+randomUUID()+'.tmp'
  fs.writeFileSync(temp,json(data),{flag:'wx',mode:0o600,flush:true})
  fs.renameSync(temp,file)
}
export const read = file => JSON.parse(fs.readFileSync(file,'utf8'))

// Publish a complete lock without replacing an existing owner's file.
export async function locked(dir, fn) {
  const lock = child(dir,'lock')
  const tmp = join(dir,randomUUID()+'.lock')
  fs.writeFileSync(tmp,String(process.pid),{flag:'wx',mode:0o600})
  try {
    if (stat(lock)) {
      const pid = Number(fs.readFileSync(lock,'utf8'))
      ensure(Number.isSafeInteger(pid) && pid>0, '运行锁无效')
      try { process.kill(pid,0) }
      catch (e) {
        if (e.code!=='ESRCH') throw e
        if (fs.readFileSync(lock,'utf8')===String(pid)) fs.unlinkSync(lock)
      }
    }
    ensure(!stat(lock),'该迁移正在执行')
    try { fs.linkSync(tmp,lock) }
    catch (err) {
      if (err.code==='EEXIST') throw Error('该迁移正在执行')
      throw Error('迁移记录目录需要支持硬链接 '+dir+' ('+err.code+')')
    }
    try { return await fn() }
    finally { fs.unlinkSync(lock) }
  } finally { fs.unlinkSync(tmp) }
}
