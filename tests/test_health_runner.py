import importlib.util
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
spec = importlib.util.spec_from_file_location('runner', SCRIPTS / 'run-openclaw-checks.py')
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


class HealthRunnerTests(unittest.TestCase):
    def test_doctor_partitions_preserve_default_coverage_and_findings(self):
        from unittest.mock import patch
        commands = []
        def launch(argv, **kwargs):
            commands.append(argv)
            selected = '--only' in argv
            data = {'ok': selected, 'checksRun': 1 if selected else 42,
                    'checksSkipped': 73 if selected else 32,
                    'findings': [] if selected else [{'checkId': 'core/test', 'severity': 'warning'}]}
            return subprocess.CompletedProcess(argv, 0 if selected else 1, json.dumps(data), '')
        with patch.object(runner.subprocess, 'run', side_effect=launch):
            result = runner.run_doctor(['openclaw', 'doctor', '--deep', '--json'], {})
        data = json.loads(result.stdout)
        self.assertEqual(result.returncode, 0)
        self.assertFalse(data['ok'])
        self.assertTrue(data['inspectionComplete'])
        self.assertEqual((data['checksRun'], data['checksSkipped']), (43, 31))
        self.assertEqual(len(data['findings']), 1)
        self.assertEqual([c[-2] for c in commands], ['--only', '--skip'])
        self.assertTrue(all('--deep' in c and '--json' in c and '--lint' in c for c in commands))

    def test_doctor_failed_partition_does_not_hide_incomplete_coverage(self):
        from unittest.mock import patch
        good = {'ok': True, 'checksRun': 1, 'checksSkipped': 73, 'findings': []}
        with patch.object(runner.subprocess, 'run', side_effect=[
                subprocess.CompletedProcess([], -9, '', 'killed'),
                subprocess.CompletedProcess([], 0, json.dumps(good), '')]):
            result = runner.run_doctor(['openclaw', 'doctor', '--deep', '--json'], {})
        data = json.loads(result.stdout)
        self.assertEqual(result.returncode, 1)
        self.assertFalse(data['ok'])
        self.assertFalse(data['inspectionComplete'])
        self.assertTrue(data['errors'])

    def test_custom_configuration_is_preserved(self):
        from unittest.mock import patch
        import contextlib
        import io
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            custom = root / 'profile-config.json'
            custom.write_text('{}')
            (root / 'state').mkdir()
            (root / 'state/openclaw.sqlite').touch()
            captured = {}
            def checks(commands, env, persist):
                captured.update(env)
                return []
            with patch.dict(os.environ, {'OPENCLAW_STATE_DIR': str(root), 'OPENCLAW_CONFIG_PATH': str(custom)}), patch.object(runner, 'HERE', root / 'workspace/skills/z-agent-health-report/scripts'), patch.object(runner, 'run_checks', checks), patch.object(sys, 'argv', ['runner', '--mode', 'daily']), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(runner.main(), 0)
            self.assertEqual(captured['OPENCLAW_CONFIG_PATH'], str(custom))

    def test_waits_for_exit_and_continues_after_failed_check(self):
        with tempfile.TemporaryDirectory() as d:
            marker = Path(d) / 'active'
            first = 'import pathlib,time,sys;p=pathlib.Path(sys.argv[1]);p.write_text("active");time.sleep(0.1);p.unlink();sys.exit(3)'
            second = 'import pathlib,sys;sys.exit(9 if pathlib.Path(sys.argv[1]).exists() else 0)'
            saved = []
            commands = [('doctor', [sys.executable, '-c', first, str(marker)]), ('health', [sys.executable, '-c', second, str(marker)])]
            rows = runner.run_checks(commands, os.environ.copy(), lambda r: saved.append(len(r)), sample=lambda: None)
            self.assertEqual([r['exitCode'] for r in rows], [3, 0])
            self.assertEqual(saved, [1, 2])

    def test_memory_guard_does_not_start_heavy_command(self):
        rows = runner.run_checks([('doctor', ['/command-that-must-not-be-started'])], {}, lambda r: None,
                                 sample=lambda: {'currentBytes': 3*1024**3 - 10, 'limitBytes': 3*1024**3})
        self.assertEqual(rows[0]['execution'], 'not_checked')
        self.assertNotIn('exitCode', rows[0])

    def test_stale_database_rejected_even_when_file_exists(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / 'frank-state'
            scripts = root / 'workspace/skills/z-agent-health-report/scripts'
            scripts.mkdir(parents=True)
            shutil.copy2(SCRIPTS / 'summarize-openclaw-queues.py', scripts)
            stale = root / '.openclaw/state/openclaw.sqlite'
            stale.parent.mkdir(parents=True)
            stale.touch()
            env = dict(os.environ, HOME=str(root), OPENCLAW_STATE_DIR=str(root))
            result = subprocess.run([sys.executable, str(scripts / 'summarize-openclaw-queues.py'), '--db', str(stale)], env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn('active state database', result.stderr)

    def test_cross_agent_state_is_rejected(self):
        old_here = runner.HERE
        old_env = os.environ.copy()
        try:
            with tempfile.TemporaryDirectory() as d:
                root = Path(d) / 'victor'
                runner.HERE = root / 'workspace/skills/z-agent-health-report/scripts'
                os.environ['OPENCLAW_STATE_DIR'] = str(Path(d) / 'amanda')
                with self.assertRaisesRegex(ValueError, 'disagree'):
                    runner.active_root()
        finally:
            runner.HERE = old_here
            os.environ.clear()
            os.environ.update(old_env)

    def test_custom_home_uses_live_database_and_returns_provenance(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / 'frank-state'
            scripts = root / 'workspace/skills/z-agent-health-report/scripts'
            scripts.mkdir(parents=True)
            shutil.copy2(SCRIPTS / 'summarize-openclaw-queues.py', scripts)
            db = root / 'state/openclaw.sqlite'
            db.parent.mkdir()
            with sqlite3.connect(db) as c:
                for table in ['delivery_queue_entries', 'channel_ingress_events']:
                    c.execute('CREATE TABLE '+table+' (status TEXT,failed_at INTEGER)')
                c.execute("INSERT INTO delivery_queue_entries VALUES ('failed',1000)")
            env = dict(os.environ, HOME=str(root), OPENCLAW_STATE_DIR=str(root))
            p = subprocess.run([sys.executable, str(scripts / 'summarize-openclaw-queues.py'), '--db', str(db), '--now-ms', '100000000'], env=env, capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            data = json.loads(p.stdout)
            self.assertEqual(data['outbound']['historicalFailed'], 1)
            self.assertEqual(data['database'], str(db.resolve()))


if __name__ == '__main__':
    unittest.main()
