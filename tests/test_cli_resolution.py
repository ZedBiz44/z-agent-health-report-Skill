import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


class CliResolutionTests(unittest.TestCase):
    def modules(self):
        for relative in ('scripts/run-openclaw-checks.py', 'runtime/vps2/run-openclaw-checks.py'):
            spec = importlib.util.spec_from_file_location('runner_cli', ROOT / relative)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            yield module

    def test_vps2_ignores_global_path(self):
        for runner in self.modules():
            for name in ('frank', 'suzy', 'harry'):
                with patch.object(Path, 'is_file', return_value=True), patch.object(runner.os, 'access', return_value=True), patch.object(runner.shutil, 'which', side_effect=AssertionError('Global PATH must not be consulted')):
                    self.assertEqual(runner.cli_executable(Path('/var/lib/zedbiz/agents') / name), f'/opt/openclaw-{name}/node_modules/.bin/openclaw')

    def test_inaccessible_own_cli_does_not_fall_back(self):
        for runner in self.modules():
            with patch.object(Path, 'is_file', return_value=True), patch.object(runner.os, 'access', return_value=False), patch.object(runner.shutil, 'which', side_effect=AssertionError('No cross-agent fallback')):
                with self.assertRaisesRegex(ValueError, 'not executable'):
                    runner.cli_executable(Path('/var/lib/zedbiz/agents/frank'))

    def test_other_platforms_keep_validated_path_lookup(self):
        for runner in self.modules():
            with patch.object(Path, 'is_file', return_value=True), patch.object(runner.os, 'access', return_value=True), patch.object(runner.shutil, 'which', return_value='/usr/bin/openclaw'):
                self.assertEqual(runner.cli_executable(Path('/home/node/.openclaw')), '/usr/bin/openclaw')

    def test_missing_cli_is_explicit(self):
        for runner in self.modules():
            with patch.object(runner.shutil, 'which', return_value=None):
                with self.assertRaisesRegex(ValueError, 'not available'):
                    runner.cli_executable(Path('/home/node/.openclaw'))


if __name__ == '__main__':
    unittest.main()
