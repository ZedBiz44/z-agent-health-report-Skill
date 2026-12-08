import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load_modules():
    for path in ('scripts/collect-discord-reports.py', 'runtime/victor/collect-discord-reports.py'):
        spec = importlib.util.spec_from_file_location('section_collector', ROOT / path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        yield module


def message(identifier, content, bot='inga'):
    return {'id': str(identifier), 'content': content,
            'author': {'id': bot, 'username': bot + '-openclaw', 'bot': True}}


def report(collector):
    return '# Agent Health Report\n**Agent:** Inga\n**Mode:** Weekly\n**Overall:** Warning\n' + '\n'.join('## ' + section + '\n- None' for section in collector.SECTIONS) + '\nNo changes were made.'


class HeadingSectionTests(unittest.TestCase):
    def test_each_known_heading_wraps_at_each_word_gap(self):
        for collector in load_modules():
            for section in collector.SECTIONS:
                words = section.split()
                for gap in range(1, len(words)):
                    heading = '## ' + ' '.join(words[:gap]) + '\n' + ' '.join(words[gap:])
                    self.assertTrue(collector.has_section(heading, section), heading)

    def test_wrapped_heading_across_message_boundary(self):
        for collector in load_modules():
            text = report(collector)
            first, last = text.split('## What Needs Attention')
            messages = [message(1, first + '## What'), message(2, 'Needs Attention' + last)]
            row = next(r for r in collector.assemble(messages, 'weekly') if r['agent'] == 'Inga')
            self.assertEqual(row['collection'], 'complete')
            self.assertEqual(row['status'], 'Warning')
            self.assertEqual(row['text'], messages[0]['content'] + '\n' + messages[1]['content'])

    def test_missing_each_required_section_remains_unknown(self):
        for collector in load_modules():
            for section in collector.SECTIONS:
                text = report(collector).replace('## ' + section + '\n- None', '- Mention only: ' + section)
                row = next(r for r in collector.assemble([message(1, text)], 'weekly') if r['agent'] == 'Inga')
                self.assertEqual(row['collection'], 'incomplete')
                self.assertEqual(row['status'], 'Unknown')
                self.assertIn(section, row['missingSections'])

    def test_does_not_join_blank_lines_bullets_or_other_headings(self):
        invalid = ['## What\n\nNeeds Attention', '## What\n- Needs Attention',
                   '## What\n## Needs Attention', '### What Needs Attention',
                   'What Needs Attention', '## What Needs Attention extra',
                   '## Needs What Attention', '## What\nbody\nNeeds Attention']
        for collector in load_modules():
            for text in invalid:
                self.assertFalse(collector.has_section(text, 'What Needs Attention'), text)

    def test_crlf_tabs_and_inline_spacing(self):
        for collector in load_modules():
            self.assertTrue(collector.has_section('## What\tNeeds  Attention\r\n', 'What Needs Attention'))
            self.assertTrue(collector.has_section('## What \r\n\tNeeds Attention\r\n', 'What Needs Attention'))

    def test_missing_footer_stays_incomplete(self):
        for collector in load_modules():
            text = report(collector).replace('What Needs Attention', 'What\nNeeds Attention').replace('No changes were made.', '')
            row = next(r for r in collector.assemble([message(1, text)], 'weekly') if r['agent'] == 'Inga')
            self.assertEqual(row['collection'], 'incomplete')
            self.assertEqual(row['status'], 'Unknown')

    def test_wrong_mode_and_forwarded_reports_stay_rejected(self):
        for collector in load_modules():
            self.assertTrue(all(r['collection'] == 'missing' for r in collector.assemble([message(1, report(collector))], 'daily')))
            self.assertTrue(all(r['collection'] == 'missing' for r in collector.assemble([message(1, report(collector), bot='victor')], 'weekly')))


if __name__ == '__main__':
    unittest.main()
