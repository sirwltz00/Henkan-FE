"""EVEC patching must validate both DBTool output files before changing either."""
import os
import struct
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from u2v import dbtool_io  # noqa: E402


def _database_with_evec_name(name=b'aX1'):
    record = name.ljust(30, b'\0') + b'\0'
    chunk_size = 16 + len(record)
    return b'PHDC' + struct.pack('<III', chunk_size, 0, 1) + record + b'REST'


class EvecPatchPreflight(unittest.TestCase):
    def test_both_artifacts_are_patched_and_keep_their_size(self):
        with tempfile.TemporaryDirectory() as root:
            base = os.path.join(root, 'Singer')
            for ext in ('.dat', '.tree'):
                with open(base + ext, 'wb') as stream:
                    stream.write(_database_with_evec_name())
            before = [os.path.getsize(base + ext) for ext in ('.dat', '.tree')]

            renamed = dbtool_io.patch_evec_names(base)

            self.assertEqual(renamed, 2)
            for ext in ('.dat', '.tree'):
                with open(base + ext, 'rb') as stream:
                    data = stream.read()
                self.assertIn(b'a#1', data)
                self.assertNotIn(b'aX1', data)
            self.assertEqual(before, [os.path.getsize(base + ext) for ext in ('.dat', '.tree')])

    def test_second_replace_failure_restores_first_original(self):
        with tempfile.TemporaryDirectory() as root:
            base = os.path.join(root, 'Singer')
            originals = {}
            for ext in ('.dat', '.tree'):
                originals[base + ext] = _database_with_evec_name()
                with open(base + ext, 'wb') as stream:
                    stream.write(originals[base + ext])

            real_replace = os.replace
            calls = {'count': 0}
            def fail_second_replace(source, destination):
                calls['count'] += 1
                if calls['count'] == 2:
                    raise OSError('simulated sharing violation')
                return real_replace(source, destination)

            with mock.patch.object(dbtool_io.os, 'replace', side_effect=fail_second_replace):
                with self.assertRaisesRegex(OSError, 'simulated sharing violation'):
                    dbtool_io.patch_evec_names(base)

            for fn, original in originals.items():
                with open(fn, 'rb') as stream:
                    self.assertEqual(stream.read(), original)

    def test_missing_dat_is_reported_before_tree_is_modified(self):
        with tempfile.TemporaryDirectory() as root:
            base = os.path.join(root, 'Singer')
            tree = base + '.tree'
            original = b'TREE-DATA-UNCHANGED'
            with open(tree, 'wb') as stream:
                stream.write(original)

            with self.assertRaisesRegex(FileNotFoundError, r'missing: .*Singer\.dat'):
                dbtool_io.patch_evec_names(base)

            with open(tree, 'rb') as stream:
                self.assertEqual(stream.read(), original)

    def test_missing_tree_is_reported_before_dat_is_modified(self):
        with tempfile.TemporaryDirectory() as root:
            base = os.path.join(root, 'Singer')
            dat = base + '.dat'
            original = b'DAT-DATA-UNCHANGED'
            with open(dat, 'wb') as stream:
                stream.write(original)

            with self.assertRaisesRegex(FileNotFoundError, r'missing: .*Singer\.tree'):
                dbtool_io.patch_evec_names(base)

            with open(dat, 'rb') as stream:
                self.assertEqual(stream.read(), original)


if __name__ == '__main__':
    unittest.main()
