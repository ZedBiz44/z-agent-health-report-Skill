#!/usr/bin/env python3
"""Build the two declared Victor packages with exact LF-normalized manifests."""
from pathlib import Path
import hashlib,json
root=Path(__file__).resolve().parents[1]
packages={
 'z-victor-morning-fleet-diagnosis':('victor-morning-manifest.json',['SKILL.md','references/markdown-size-policy.md','scripts/audit-markdown-sizes.py','scripts/probe-markdown-sizes.py']),
 'z-victor-diagnosis-and-solutions':('victor-diagnosis-manifest.json',['SKILL.md','references/fleet-safeguards.md','references/verified-patterns.md','references/repair-authority.md','references/issues-diagnosis-solutions.md'])}
for name,(manifest_name,files) in packages.items():
 src=root/'skills'/name;dst=root/'dist'/name;hashes={}
 for rel in files:
  data=(src/rel).read_bytes().replace(b'\r\n',b'\n');(src/rel).write_bytes(data);p=dst/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data);hashes[rel]=hashlib.sha256(data).hexdigest()
 assert {str(p.relative_to(dst)) for p in dst.rglob('*') if p.is_file()}==set(files),'Unexpected runtime file'
 (root/'dist'/manifest_name).write_text(json.dumps({'skill':name,'runtime':'dist/'+name,'files':hashes},indent=2)+'\n')
 print(name,hashes)
