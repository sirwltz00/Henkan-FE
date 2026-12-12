"""A DBTool that stops responding is reported as that (not as a bad dictionary) and is started again.

    python -I -m unittest discover -s tests -v
"""
import os
import sys
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from u2v import dbtool_build as B, explain as E  # noqa: E402


def tool(responding):
    t = B.DBTool.__new__(B.DBTool)
    t.log = lambda *a: None
    t._menu = lambda cmd: None
    t._file_dialog = lambda title, path: None
    t._alive = lambda: True
    t._responding = lambda: responding

    def no_dialog(title, timeout=30):
        raise B.DBToolError('timed out waiting for %s. On screen: [] ; []' % title)
    t._dialog = no_dialog
    return t


class NewDb(unittest.TestCase):
    def test_frozen_is_not_blamed_on_the_dictionary(self):
        with self.assertRaises(B.DBToolFrozen) as cm:
            tool(False).new_db(r'C:\t\dictionary.txt', r'C:\db\X')
        self.assertIn('stopped responding', str(cm.exception))
        self.assertNotIn('did not take', str(cm.exception))

    def test_a_responding_tool_keeps_the_plain_error(self):
        with self.assertRaises(B.DBToolError) as cm:
            tool(True).new_db(r'C:\t\dictionary.txt', r'C:\db\X')
        self.assertNotIsInstance(cm.exception, B.DBToolFrozen)
        self.assertIn('Singer database Path & Name', str(cm.exception))


class NewDbArtifactWait(unittest.TestCase):
    def test_wait_requires_both_files_and_three_stable_observations(self):
        import tempfile
        with tempfile.TemporaryDirectory() as root:
            base = os.path.join(root, 'Singer')
            tree = base + '.tree'
            dat = base + '.dat'
            with open(tree, 'wb') as stream:
                stream.write(b'T' * 128)

            t = B.DBTool.__new__(B.DBTool)
            observations = []

            def fake_wait(condition, timeout, what, poll=0.5):
                self.assertIn('.dat and .tree', what)
                # A .tree-only result must not satisfy the readiness condition.
                observations.append(condition())
                self.assertFalse(observations[-1])
                with open(dat, 'wb') as stream:
                    stream.write(b'D' * 128)
                # First and second identical samples are not enough.
                observations.append(condition())
                self.assertFalse(observations[-1])
                observations.append(condition())
                self.assertFalse(observations[-1])
                # Third identical sample means both files are present and stable.
                observations.append(condition())
                self.assertTrue(observations[-1])

            t._wait = fake_wait
            t._wait_for_db_artifacts(base)
            self.assertEqual(observations, [False, False, False, True])

    def test_timeout_reports_which_database_artifact_is_missing(self):
        import tempfile
        with tempfile.TemporaryDirectory() as root:
            base = os.path.join(root, 'Singer')
            with open(base + '.tree', 'wb') as stream:
                stream.write(b'T' * 128)
            t = B.DBTool.__new__(B.DBTool)

            def fake_wait(condition, timeout, what, poll=0.5):
                self.assertFalse(condition())
                raise B.DBToolError('timed out waiting for database files')

            t._wait = fake_wait
            with self.assertRaisesRegex(B.DBToolError, r'Singer\.dat \(missing or inaccessible\)'):
                t._wait_for_db_artifacts(base)

    def test_wait_resets_stability_when_file_size_changes(self):
        import tempfile
        with tempfile.TemporaryDirectory() as root:
            base = os.path.join(root, 'Singer')
            for ext in ('.dat', '.tree'):
                with open(base + ext, 'wb') as stream:
                    stream.write(b'A' * 128)
            t = B.DBTool.__new__(B.DBTool)
            states = []

            def fake_wait(condition, timeout, what, poll=0.5):
                states.append(condition())
                self.assertFalse(states[-1])
                with open(base + '.dat', 'ab') as stream:
                    stream.write(b'B' * 16)
                states.append(condition())
                self.assertFalse(states[-1])
                states.append(condition())
                self.assertFalse(states[-1])
                states.append(condition())
                self.assertTrue(states[-1])

            t._wait = fake_wait
            t._wait_for_db_artifacts(base)
            self.assertEqual(states, [False, False, False, True])


class Retry(unittest.TestCase):
    def build(self, effects, hidden):
        calls = []

        def fake(exe, work, db, name, dic, lang, log, desktop=None):
            r = effects[len(calls)]
            calls.append(desktop)
            if isinstance(r, Exception):
                raise r
            return r
        with mock.patch.object(B, '_build', fake), mock.patch.object(B, '_copy_seg'), mock.patch.object(B, '_boost'), \
                mock.patch.object(B, '_remove_db'), mock.patch.object(B, '_mkdtemp', return_value='nowhere'), \
                mock.patch.object(B.shutil, 'rmtree'), mock.patch.object(B.shutil, 'copy'), \
                mock.patch.object(B, '_on_hidden_desktop', lambda fn: fn('desk')):
            out = B._build_fresh('exe', 'seg', 'db', 'n', os.path.join('seg', 'dictionary.txt'), 'Japanese',
                                 lambda *a: None, {}, hidden)
        return out, calls

    def test_shown_build_starts_over_once(self):
        out, calls = self.build([B.DBToolFrozen('stopped responding'), ['ok']], False)
        self.assertEqual(out, ['ok'])
        self.assertEqual(len(calls), 2)

    def test_hidden_build_moves_on_to_shown(self):
        out, calls = self.build([B.DBToolFrozen('stopped responding'), []], True)
        self.assertEqual(out, [])
        self.assertEqual(calls, ['desk', None])

    def test_gives_up_after_the_last_try(self):
        with self.assertRaises(B.DBToolFrozen):
            self.build([B.DBToolFrozen('a'), B.DBToolFrozen('b')], False)


class Words(unittest.TestCase):
    def test_says_the_dictionary_is_fine(self):
        title, fix = E.explain('error: ' + B.FROZEN % r'C:\t\dictionary.txt')
        self.assertIn('froze', title)
        self.assertNotIn('could not find', title)
        self.assertIn('Show the DBTool', fix)

    def test_a_missing_dictionary_is_still_that(self):
        title, _fix = E.explain('error: no dictionary.txt in the folder')
        self.assertIn('could not find the phonetic dictionary', title)


if __name__ == '__main__':
    unittest.main()
