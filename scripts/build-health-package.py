#!/usr/bin/env python3
"""Build the declared health-report runtime without fleet collector tooling."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
files = ['SKILL.md', 'scripts/run-openclaw-checks.py',
         'scripts/summarize-openclaw-queues.py',
         'references/organization-profile.md',
         'references/zedbiz-health-policy.md',
         'references/zedbiz-approved-notices.md']
destination = root / 'dist/z-agent-health-report'
hashes = {}
for name in files:
    data = (root / name).read_bytes().replace(b'\r\n', b'\n').rstrip(b'\n') + b'\n'
    target = destination / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    hashes[name] = hashlib.sha256(data).hexdigest()
assert {str(p.relative_to(destination)).replace('\\', '/')
        for p in destination.rglob('*') if p.is_file()} == set(files)
(root / 'dist/health-manifest.json').write_text(
    json.dumps({'skill': 'z-agent-health-report', 'files': hashes}, indent=2) + '\n')
print(json.dumps(hashes))
