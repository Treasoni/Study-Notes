import { spawnSync } from 'node:child_process'

export const windows = process.platform==='win32'
process.env.STUDY_NODE=process.execPath
process.env.PYTHONUTF8='1'
process.env.PYTHONIOENCODING='utf-8'
process.env.PYTHONDONTWRITEBYTECODE='1'

export function python(enhanced=false) {
  const override = process.env.STUDY_PYTHON
  const launchers = windows ? [['py','-3.12'],['py','-3']] : []
  const candidates = override ? [[override]] :
    [['python3.12'], ...launchers, ['python3'],['python']]
  for (const [bin,...flags] of candidates) {
    const probe = spawnSync(bin,[...flags,'-B','-c',
      (enhanced?'import ssl;':'')+'import sys;print(sys.executable);sys.exit(0 if sys.version_info>=(3,9) and '+
      (enhanced ? 'ssl.OPENSSL_VERSION.startswith("OpenSSL ") and ssl.OPENSSL_VERSION_INFO>=(1,1,1)' : 'True')+' else 1)'],
      {encoding:'utf8',timeout:6000,windowsHide:true})
    if (probe.status===0 && probe.stdout.trim()) return probe.stdout.trim()
  }
  throw Error('需要 Python 3.9+'+(enhanced?' 和 OpenSSL 1.1.1+':'')+'，可用 STUDY_PYTHON 指定解释器路径')
}

export function run(bin,args,options={}) {
  const result=spawnSync(bin,args,{stdio:'inherit',windowsHide:true,...options})
  if (result.error) throw result.error
  if (result.status!==0) process.exit(result.status || 1)
}
