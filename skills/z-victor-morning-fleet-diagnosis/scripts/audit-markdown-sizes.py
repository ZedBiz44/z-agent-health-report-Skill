#!/usr/bin/env python3
"""Serial fleet Markdown-size inventory through Victor's existing approved SSH aliases."""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import subprocess

HOSTS={'vps1-new':['amanda','edith','maggie','marsha','victor'],'vps2':['frank','harry','suzy'],'vps3':['ruby','roy'],'vps4':['rocky','terry'],'vps5':['gohzed','grogar','inga','vivian','wilma']}
BASE=Path('/home/node/.openclaw/workspace/artifacts/markdown-size-audit')


def summarize(hosts):
    rows=[a for h in hosts for a in h['agents']]
    statuses={}
    for a in rows:
        for f in a.get('files',[]):statuses[f['status']]=statuses.get(f['status'],0)+1
    return {'expected_agents':sum(len(h['expected']) for h in hosts),'returned_agents':len(rows),'agents_with_unknowns':sum(a.get('status')=='unknown' or bool(a.get('unknowns')) or any(f['status']=='unknown' for f in a.get('files',[])) for a in rows),'file_status_counts':statuses,'combined_budget_risks':sum(a.get('combined',{}).get('status')=='combined_budget_risk' for a in rows)}


def main():
    p=argparse.ArgumentParser();p.add_argument('--host',choices=HOSTS);p.add_argument('--agent');p.add_argument('--stdout',action='store_true');args=p.parse_args()
    hosts={args.host:HOSTS[args.host]} if args.host else HOSTS
    if args.agent:
        if not args.host or args.agent not in hosts[args.host]:p.error('Pilot agent must belong to selected host')
        hosts={args.host:[args.agent]}
    script=Path(__file__).with_name('probe-markdown-sizes.py').read_text()
    results=[];now=dt.datetime.now(dt.timezone.utc)
    for host,agents in hosts.items():
        cmd=['ssh','-T','-o','BatchMode=yes','-o','ConnectTimeout=8','-o','ServerAliveInterval=10','-o','ServerAliveCountMax=2',host,'sudo','-n','python3','-','--agents',','.join(agents)]
        try:
            q=subprocess.run(cmd,input=script,capture_output=True,text=True,timeout=240)
            data=json.loads(q.stdout) if q.returncode==0 else {'agents':[{'agent':a,'status':'unknown','reason':'SSH/permission/command failure','exit_code':q.returncode} for a in agents]}
            actual=[a.get('agent') for a in data.get('agents',[])]
            if sorted(actual)!=sorted(agents):raise ValueError('Incomplete or unexpected agent response')
        except Exception as exc:data={'agents':[{'agent':a,'status':'unknown','reason':type(exc).__name__} for a in agents]}
        results.append({'host':host,'expected':agents,'agents':data['agents']})
    record={'checked_utc':now.isoformat(),'schema':1,'roster':'December3snapshot; compare against current Agent Registry before weekly use; stale roster means incomplete coverage','read_only':True,'hosts':results,'summary':summarize(results),'limits':'No MD content collected; no automatic editing, limit raising, repairs or new schedules. File-size results do not certify actual injection.'}
    if args.stdout:print(json.dumps(record));return
    BASE.mkdir(parents=True,exist_ok=True,mode=0o700)
    path=BASE/(now.strftime('%Y%m%dT%H%M%S%fZ')+'.json')
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'w') as f:json.dump(record,f,indent=2)
    print(json.dumps({'artifact':str(path),'summary':record['summary']}))


if __name__=='__main__':main()
