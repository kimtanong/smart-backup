import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile

def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()

def inventory(root):
    result = {}
    for p in sorted(root.rglob('*')):
        if p.is_symlink() or not (p.is_file() or p.is_dir()):
            raise ValueError(f'Unsupported entry: {p}')
        if p.is_file():
            result[p.relative_to(root).as_posix()] = digest(p)
    return result

def create(source, dest):
    if source.is_symlink() or dest.is_symlink():
        raise ValueError('Symlink root unsupported')
    source, dest = source.resolve(), dest.resolve()
    if not source.is_dir() or dest.exists() or source == dest or source in dest.parents:
        raise ValueError('Use an existing source and a new destination outside it')
    if not dest.parent.is_dir():
        raise ValueError('Destination parent must exist')
    expected = inventory(source)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        stage = Path(temp)/'snapshot'
        stage.mkdir()
        shutil.copytree(source, stage/'data', symlinks=True)
        if inventory(stage/'data') != expected or inventory(source) != expected:
            raise ValueError('Source changed during backup; retry')
        (stage/'manifest.json').write_text(json.dumps(expected,indent=2)+'\n',encoding='utf-8')
        # Reserve the destination atomically; do not overwrite existing data.
        dest.mkdir()
        try:
            os.rename(stage/'data', dest/'data')
            os.rename(stage/'manifest.json', dest/'manifest.json')
        except OSError:
            # Leave any partial snapshot for inspection, never delete user data.
            raise
    return expected

def verify(dest):
    if dest.is_symlink() or (dest/'data').is_symlink() or (dest/'manifest.json').is_symlink():
        raise ValueError('Symlink unsupported')
    if not (dest/'data').is_dir():
        raise ValueError('Missing data directory')
    expected=json.loads((dest/'manifest.json').read_text(encoding='utf-8'))
    if not isinstance(expected,dict):
        raise ValueError('Invalid manifest')
    actual=inventory(dest/'data')
    return {'missing': sorted(expected.keys()-actual.keys()),
            'extra': sorted(actual.keys()-expected.keys()),
            'changed': sorted(k for k in expected.keys() & actual.keys() if expected[k]!=actual[k])}

def main():
    p=argparse.ArgumentParser(description='Local snapshot integrity utility')
    sub=p.add_subparsers(dest='command',required=True)
    c=sub.add_parser('create'); c.add_argument('source',type=Path); c.add_argument('destination',type=Path)
    v=sub.add_parser('verify'); v.add_argument('destination',type=Path)
    a=p.parse_args()
    try:
        if a.command=='create':
            print(json.dumps({'files':len(create(a.source,a.destination))})); return 0
        result=verify(a.destination); print(json.dumps(result,indent=2)); return int(any(result.values()))
    except (OSError,ValueError) as e:
        p.exit(2,str(e)+'\n')

if __name__=='__main__':
    raise SystemExit(main())
