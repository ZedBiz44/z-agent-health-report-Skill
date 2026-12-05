#!/usr/bin/env python3
"""Read-only host probe. Returns sizes/limits, never Markdown text or secrets."""
import argparse
import json
import subprocess

RUNTIME = r'''
import os,json,re,hashlib
from pathlib import Path
MAX_READ=8*1024*1024
def metric(path,label,limit=None,preferred=None,required=False,unit='utf16'):
    row={'file':label,'path':str(path),'limit':limit,'unit':unit,'preferred_max':preferred}
    try:
        if not path.exists():
            row['status']='missing_required' if required else 'not_present';return row
        row['bytes']=path.stat().st_size
        if row['bytes']>MAX_READ:row['status']='unknown';row['reason']='File exceeds bounded measurement read';return row
        data=path.read_bytes();text=data.decode('utf-8')
        row.update(characters=len(text),utf16_characters=len(text.encode('utf-16-le'))//2,lines=len(text.splitlines()),sha256=hashlib.sha256(data).hexdigest())
        size=row['utf16_characters'] if unit=='utf16' else row['characters']
        row['status']='over_runtime_limit' if limit is not None and size>limit else 'review_agents_target' if preferred and size>preferred else 'within_size_budget' if limit is not None else 'inventory_only'
    except (OSError,UnicodeError) as exc:row.update(status='unknown',reason=type(exc).__name__)
    return row
def constant(roots,name):
    # Inspect installed bootstrap constants rather than assuming another version's defaults.
    for root in roots:
        for pattern in ['dist/bootstrap-*.mjs','dist/*bootstrap*.js']:
            for p in sorted(root.glob(pattern))[:30]:
                if p.stat().st_size>2*1024*1024:continue
                match=re.search(r'const\s+'+re.escape(name)+r'\s*=\s*(\d+(?:e\d+)?)\s*;',p.read_text(errors='replace'))
                if match:return int(float(match[1])),str(p)
    return None,None
platform=AUDIT_PLATFORM
rows=[];limits={};unknown=[]
if platform=='openclaw':
    state=Path(AUDIT_STATE or os.environ.get('OPENCLAW_STATE_DIR',str(Path.home()/'.openclaw')))
    config=Path(AUDIT_CONFIG or os.environ.get('OPENCLAW_CONFIG_PATH',str(state/'openclaw.json')))
    cfg=json.loads(config.read_text());agents=cfg.get('agents',{});defaults=agents.get('defaults',{})
    entries=agents.get('entries',{})
    override=entries.get('main',{}) if isinstance(entries,dict) else next((x for x in entries if x.get('id')=='main'),{})
    if not override:override=next((x for x in agents.get('list',[]) if x.get('id')=='main'),{})
    workspace=Path(override.get('workspace') or defaults.get('workspace') or str(state/'workspace'))
    roots=[Path('/app'),Path('/usr/local/lib/node_modules/openclaw')]+[Path(p) for p in AUDIT_CODE_ROOTS]
    def resolve(key,symbol):
        value=override.get(key,defaults.get(key))
        if isinstance(value,(int,float)) and not isinstance(value,bool) and value>0:return int(value),'live config'
        return constant(roots,symbol)
    per,per_source=resolve('bootstrapMaxChars','DEFAULT_BOOTSTRAP_MAX_CHARS')
    total,total_source=resolve('bootstrapTotalMaxChars','DEFAULT_BOOTSTRAP_TOTAL_MAX_CHARS')
    user,user_source=constant(roots,'USER_BOOTSTRAP_MAX_CHARS')
    limits={'per_file':per,'combined':total,'user':user,'sources':{'per_file':per_source,'combined':total_source,'user':user_source}}
    if any(v is None for v in [per,total,user]):unknown.append('One or more effective bootstrap limits unavailable from config/installed runtime')
    recognized={'AGENTS.md','SOUL.md','IDENTITY.md','USER.md','MEMORY.md','BOOTSTRAP.md'}
    names=recognized|{p.name for p in workspace.glob('*.md') if p.is_file()}
    for name in sorted(names):
        limit=min(per,user) if name=='USER.md' and per is not None and user is not None else per if name in recognized else None
        row=metric(workspace/name,name,limit,17000 if name=='AGENTS.md' else None,name=='AGENTS.md')
        if name=='AGENTS.md':row['standard']='Jack-approved target12000-17000UTF16; above17000 requires documented exception and fresh tail-rule verification; below12000 does not require padding'
        if name in ['MEMORY.md','BOOTSTRAP.md']:row['loading']='Conditional context; inventory is not proof of injection'
        if name in ['TOOLS.md','HEARTBEAT.md']:row['loading']='Legacy file: verify installed runtime/hooks; not counted automatically'
        if name not in recognized:row['standard']='Inventory only; no invented size standard'
        rows.append(row)
    # A conservative potential set, not a claim about which files a particular session injected.
    core=[r for r in rows if r['file'] in recognized and 'utf16_characters' in r]
    potential=sum(min(r['utf16_characters'],r['limit']) if r['limit'] is not None else r['utf16_characters'] for r in core)
    combined={'potential_capped_characters':potential,'limit':total,'status':'combined_budget_risk' if total is not None and potential>total else 'within_potential_size_budget' if total is not None else 'unknown','scope':'Potential recognized-file set; conditional files/hook additions and session injection require separate verification; no complete-injection claim'}
    extras=cfg.get('hooks',{}).get('internal',{}).get('entries',{}).get('bootstrap-extra-files',{})
    if extras.get('enabled') and any(p not in recognized for p in extras.get('paths',[])):unknown.append('Additional bootstrap hook paths need scoped size/injection review')
else:
    import yaml
    workspace=Path(os.environ.get('HERMES_HOME',str(Path.home()/'.hermes')))
    cfg=yaml.safe_load((workspace/'config.yaml').read_text()) or {}
    context=cfg.get('context_file_max_chars')
    if not isinstance(context,int) or isinstance(context,bool) or context<=0:
        context=None;unknown.append('Hermes context_file_max_chars is dynamic/unset; effective model-dependent context cap not proven')
    mem=cfg.get('memory',{}) or {}
    # Verify fallback values in the installed memory tool before using upstream defaults.
    source=Path('/opt/hermes/tools/memory_tool.py');source_text=source.read_text()
    def mem_limit(key):
        value=mem.get(key)
        if isinstance(value,int) and not isinstance(value,bool) and value>0:return value,'live config'
        match=re.search(r'get\(["\x27]'+key+r'["\x27],\s*(\d+)\)',source_text)
        return (int(match[1]),str(source)) if match else (None,None)
    ml,ms=mem_limit('memory_char_limit');ul,us=mem_limit('user_char_limit')
    limits={'context_file':context,'memory':ml,'user':ul,'sources':{'memory':ms,'user':us},'unit':'Unicode characters, not OpenClaw UTF16'}
    for name in sorted({'AGENTS.md','SOUL.md','USER.md','MEMORY.md'}|{p.name for p in workspace.glob('*.md') if p.is_file()}):
        row=metric(workspace/name,name,context if name in ['AGENTS.md','SOUL.md'] else None,unit='unicode')
        row['standard']='Hermes context rules; OpenClaw17000 target not applied'
        rows.append(row)
    for name,cap,enabled in [('MEMORY.md',ml,mem.get('memory_enabled',True)),('USER.md',ul,mem.get('user_profile_enabled',True))]:
        row=metric(workspace/'memories'/name,'memories/'+name,cap,unit='unicode');row['enabled']=enabled
        if not enabled:row['loading']='Disabled memory store; inventory only, not active-context failure'
        rows.append(row)
    combined={'status':'not_applicable','scope':'OpenClaw combined bootstrap budget does not apply to Hermes'}
# Inventory skill entrypoints only. Historical artifacts, references and daily journals are not recursively scanned.
for path in sorted((workspace/'skills').glob('*/SKILL.md')):
    row=metric(path,'skills/'+path.parent.name+'/SKILL.md',unit='unicode')
    if row.get('lines',0)>500:row['status']='review_skill_line_limit'
    row['standard']='Skill entrypoint maximum500lines; no universal character cap'
    rows.append(row)
print(json.dumps({'agent':AUDIT_AGENT,'platform':platform,'workspace':str(workspace),'limits':limits,'files':rows,'combined':combined,'unknowns':unknown,'scope':'Size/inventory only, not content quality or actual prompt injection; no monitored files changed'}))
'''


def command(argv):
    return subprocess.run(argv,capture_output=True,text=True,timeout=45)


def inspect(name,containers):
    container=next((v for v in [name,'openclaw-'+name,'hermes-'+name] if v in containers),None)
    platform='hermes' if name in ['ruby','roy'] else 'openclaw'
    params={'AUDIT_AGENT':name,'AUDIT_PLATFORM':platform,'AUDIT_STATE':None,'AUDIT_CONFIG':None,'AUDIT_CODE_ROOTS':[]}
    if container:
        q=command(['docker','exec',container,'python' if platform=='hermes' else 'python3','-c', '\n'.join(k+'='+repr(v) for k,v in params.items())+'\n'+RUNTIME])
        if q.returncode: return {'agent':name,'status':'unknown','reason':'Runtime metadata probe failed','exit_code':q.returncode}
        return json.loads(q.stdout)
    if platform=='hermes':return {'agent':name,'status':'unknown','reason':'Expected Hermes container not found; verify current mapping'}
    unit=('openclaw-'+name if name in ['frank','harry','suzy'] else 'zedbiz-gateway-'+name)+'.service'
    q=command(['systemctl','show',unit,'-p','MainPID']);pid=int(q.stdout.strip().split('=')[-1] or 0)
    if pid<=0:return {'agent':name,'status':'unknown','reason':'No live owning process; runtime paths cannot be confirmed'}
    from pathlib import Path
    proc=Path('/proc')/str(pid)
    env=dict(x.split('=',1) for x in (proc/'environ').read_text().split('\0') if '=' in x)
    params['AUDIT_STATE']=env.get('OPENCLAW_STATE_DIR',str(Path(env.get('HOME','/nonexistent'))/'.openclaw'))
    params['AUDIT_CONFIG']=env.get('OPENCLAW_CONFIG_PATH',params['AUDIT_STATE']+'/openclaw.json')
    params['AUDIT_CODE_ROOTS']=['/opt/openclaw-'+name+'/node_modules/openclaw',str((proc/'cwd').resolve())]
    for arg in (proc/'cmdline').read_text().split('\0'):
        if arg.startswith('/') and arg.endswith(('.js','.mjs')):
            params['AUDIT_CODE_ROOTS'] += [str(p) for p in Path(arg).parents if p.name=='openclaw']
    q=command(['python3','-c','\n'.join(k+'='+repr(v) for k,v in params.items())+'\n'+RUNTIME])
    return json.loads(q.stdout) if q.returncode==0 else {'agent':name,'status':'unknown','reason':'Native metadata probe failed','exit_code':q.returncode}


def main():
    p=argparse.ArgumentParser();p.add_argument('--agents',required=True);args=p.parse_args()
    names=args.agents.split(',')
    allowed={'amanda','edith','maggie','marsha','victor','frank','harry','suzy','ruby','roy','rocky','terry','gohzed','grogar','inga','vivian','wilma'}
    if not set(names)<=allowed:p.error('Agent not in approved roster snapshot')
    q=command(['docker','ps','-a','--format','{{.Names}}']);containers=q.stdout.splitlines()
    results=[]
    for name in names:
        try:results.append(inspect(name,containers))
        except Exception as exc:results.append({'agent':name,'status':'unknown','reason':type(exc).__name__})
    print(json.dumps({'agents':results}))


if __name__=='__main__':main()
