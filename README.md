# Smart Backup

[![Tests](https://github.com/kimtanong/smart-backup/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/kimtanong/smart-backup/actions/workflows/tests.yml)

Create a new local snapshot with a SHA-256 integrity manifest, and verify a snapshot before recovery. Never overwrites an existing snapshot; symlinks and special files are rejected. Not incremental, encrypted, or a replacement for off-site backups. Use a quiescent trusted source; concurrent changes and hostile filesystem races are outside this prototype's scope.

## Usage

Python 3.9+; standard library only.

```sh
python backup.py create ./source ./snapshot-001
python backup.py verify ./snapshot-001
```

## Development

Run `python -m unittest -v`. CI runs the unit tests on Python 3.11, 3.12 and 3.14; see the live status badge above. Review limitations before real-world use.

Issues and pull requests welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

Maintainer: Kim Angelo Tanong (Kim Tanong) — https://kimangelotanong.pages.dev/

[MIT License](LICENSE).
