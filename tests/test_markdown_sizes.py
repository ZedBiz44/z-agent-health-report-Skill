import contextlib
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest


def load(name):
    p=Path(__file__).resolve().parents[1]/'skills/z-victor-morning-fleet-diagnosis/scripts'/(name+'.py');spec=importlib.util.spec_from_file_location(name,p);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module


probe=load('probe-markdown-sizes');audit=load('audit-markdown-sizes')


class BoundaryTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name);self.ws=self.root/'workspace';self.ws.mkdir()
        self.app=self.root/'runtime';(self.app/'dist').mkdir(parents=True)
        (self.app/'dist/bootstrap-test.mjs').write_text('const DEFAULT_BOOTSTRAP_MAX_CHARS = 2e4;\nconst DEFAULT_BOOTSTRAP_TOTAL_MAX_CHARS = 6e4;\nconst USER_BOOTSTRAP_MAX_CHARS = 4e3;\n')
        self.cfg={'agents':{'defaults':{'workspace':str(self.ws),'bootstrapMaxChars':24000,'bootstrapTotalMaxChars':60000}}}
        (self.ws/'AGENTS.md').write_text('A')

    def tearDown(self):self.temp.cleanup()

    def run_probe(self):
        path=self.root/'openclaw.json';path.write_text(json.dumps(self.cfg))
        files=[p for p in self.ws.rglob('*') if p.is_file()];before={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
        scope={'AUDIT_AGENT':'fixture','AUDIT_PLATFORM':'openclaw','AUDIT_STATE':str(self.root),'AUDIT_CONFIG':str(path),'AUDIT_CODE_ROOTS':[str(self.app)]}
        out=io.StringIO()
        with contextlib.redirect_stdout(out):exec(probe.RUNTIME,scope)
        self.assertEqual(before,{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in files})
        self.assertNotIn('PRIVATE_SENTINEL_CONTENT',out.getvalue())
        return json.loads(out.getvalue())

    def row(self,d,name):return next(r for r in d['files'] if r['file']==name)

    def test_preferred_boundary_and_runtime_limit_are_distinct(self):
        for count,status in [(14001,'within_size_budget'),(17000,'within_size_budget'),(17001,'review_agents_target'),(24000,'review_agents_target'),(24001,'over_runtime_limit')]:
            (self.ws/'AGENTS.md').write_text('x'*count);self.assertEqual(self.row(self.run_probe(),'AGENTS.md')['status'],status)

    def test_utf16_handles_non_bmp_characters(self):
        (self.ws/'AGENTS.md').write_text('\U0001f600'*8501)
        row=self.row(self.run_probe(),'AGENTS.md');self.assertEqual(row['characters'],8501);self.assertEqual(row['utf16_characters'],17002);self.assertEqual(row['status'],'review_agents_target')

    def test_user_has_separate_cap(self):
        (self.ws/'USER.md').write_text('u'*4001)
        row=self.row(self.run_probe(),'USER.md');self.assertEqual(row['limit'],4000);self.assertEqual(row['status'],'over_runtime_limit')

    def test_combined_budget_is_a_risk_not_injection_proof(self):
        self.cfg['agents']['defaults']['bootstrapTotalMaxChars']=10
        (self.ws/'SOUL.md').write_text('s'*10)
        self.assertEqual(self.run_probe()['combined']['status'],'combined_budget_risk')

    def test_unknown_encoding_and_missing_required_are_not_passes(self):
        (self.ws/'AGENTS.md').unlink();(self.ws/'SOUL.md').write_bytes(b'\xff')
        d=self.run_probe();self.assertEqual(self.row(d,'AGENTS.md')['status'],'missing_required');self.assertEqual(self.row(d,'SOUL.md')['status'],'unknown')

    def test_no_content_leak_and_no_invented_general_limit(self):
        (self.ws/'OTHER.md').write_text('PRIVATE_SENTINEL_CONTENT')
        row=self.row(self.run_probe(),'OTHER.md');self.assertIsNone(row['limit']);self.assertEqual(row['status'],'inventory_only')

    def test_skill_line_limit(self):
        folder=self.ws/'skills/example';folder.mkdir(parents=True);(folder/'SKILL.md').write_text('line\n'*501)
        self.assertEqual(self.row(self.run_probe(),'skills/example/SKILL.md')['status'],'review_skill_line_limit')

    def test_missing_host_results_preserve_coverage_gap(self):
        result=audit.summarize([{'expected':['one','two'],'agents':[{'agent':'one','files':[]},{'agent':'two','status':'unknown'}]}])
        self.assertEqual(result['expected_agents'],2);self.assertEqual(result['agents_with_unknowns'],1)


if __name__=='__main__':unittest.main()
