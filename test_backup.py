import unittest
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
