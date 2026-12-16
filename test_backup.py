import unittest
import json
import os
from unittest.mock import patch
from tempfile import TemporaryDirectory
from pathlib import Path
from backup import create, verify

class BackupTests(unittest.TestCase):
    def test_roundtrip_and_tamper(self):
        with TemporaryDirectory() as t:
            s=Path(t)/'src'; s.mkdir(); (s/'a').write_text('hello')
            d=Path(t)/'snap'; create(s,d)
            self.assertFalse(any(verify(d).values()))
            (d/'data'/'a').write_text('changed')
            self.assertEqual(verify(d)['changed'],['a'])
            (d/'data'/'b').touch()
            self.assertEqual(verify(d)['extra'],['b'])
    def test_no_overwrite_or_nested(self):
        with TemporaryDirectory() as t:
            s=Path(t)/'src'; s.mkdir(); d=Path(t)/'snap'; d.mkdir()
            for target in (d,s/'nested'):
                with self.assertRaises(ValueError): create(s,target)
    def test_missing(self):
        with TemporaryDirectory() as t:
            s=Path(t)/'src'; s.mkdir(); (s/'a').touch()
            d=Path(t)/'snap'; create(s,d); (d/'data'/'a').unlink()
            self.assertEqual(verify(d)['missing'],['a'])

    def test_invalid_manifest_is_rejected(self):
        with TemporaryDirectory() as t:
            s = Path(t)/'src'
            s.mkdir()
            (s/'a').write_text('hello')
            d = Path(t)/'snap'
            create(s, d)
            manifest = d/'manifest.json'
            checksum = json.loads(manifest.read_text())['a']
            invalid = [
                '[]',
                '{"a": "not a checksum"}',
                json.dumps({'a': None}),
                json.dumps({'../a': checksum}),
                json.dumps({'/a': checksum}),
                json.dumps({'a//b': checksum}),
                json.dumps({'a/./b': checksum}),
                json.dumps({'a/': checksum}),
                json.dumps({'': checksum}),
                '{"a": "' + checksum + '", "a": "' + checksum + '"}',
            ]
            for payload in invalid:
                with self.subTest(payload=payload):
                    manifest.write_text(payload)
                    with self.assertRaises(ValueError):
                        verify(d)
                    self.assertEqual((d/'data'/'a').read_text(), 'hello')

    @unittest.skipUnless(hasattr(os, 'mkfifo'), 'FIFO requires POSIX support')
    def test_manifest_fifo_is_rejected_without_reading(self):
        with TemporaryDirectory() as t:
            s = Path(t)/'src'
            s.mkdir()
            d = Path(t)/'snap'
            create(s, d)
            manifest = d/'manifest.json'
            manifest.unlink()
            os.mkfifo(manifest)
            with patch.object(Path, 'read_text',
                              side_effect=AssertionError('Must not read FIFO')):
                with self.assertRaises(ValueError):
                    verify(d)

    def test_empty_snapshot(self):
        with TemporaryDirectory() as t:
            s = Path(t)/'src'
            s.mkdir()
            d = Path(t)/'snap'
            create(s, d)
            self.assertEqual(verify(d), {'missing': [], 'extra': [], 'changed': []})
