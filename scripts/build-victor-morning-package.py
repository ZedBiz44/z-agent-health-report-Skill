#!/usr/bin/env python3
"""Build only the declared Victor morning runtime files, normalized to LF."""
from pathlib import Path
import hashlib
import json

root=Path(__file__).resolve().parents[1]
source=root/'skills/z-victor-morning-fleet-diagnosis'
dest=root/'dist/z-victor-morning-fleet-diagnosis'
files=['SKILL.md','references/markdown-size-policy.md','scripts/audit-markdown-sizes.py','scripts/probe-markdown-sizes.py']
hashes={}
for name in files:
    path=source/name;data=path.read_bytes().replace(b'\r\n',b'\n')
    path.write_bytes(data)
    target=dest/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
    hashes[name]=hashlib.sha256(data).hexdigest()
actual={p.relative_to(dest).as_posix() for p in dest.rglob('*') if p.is_file()}
assert actual==set(files),'Unexpected runtime package file'
manifest={'skill':'z-victor-morning-fleet-diagnosis','runtime':'dist/z-victor-morning-fleet-diagnosis','files':hashes}
(root/'dist/victor-morning-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps(manifest))
