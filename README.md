# Smart Backup

Create a new local snapshot with a SHA-256 integrity manifest, and verify a snapshot before recovery. Never overwrites an existing snapshot; symlinks and special files are rejected. Not incremental, encrypted, or a replacement for off-site backups. Use a quiescent trusted source; concurrent changes and hostile filesystem races are outside this prototype's scope.

## Usage

Python 3.9+; standard library only.

```sh
python backup.py create ./source ./snapshot-001
python backup.py verify ./snapshot-001
```

## Development

Run `python -m unittest -v`. Tests are provided; execution has not yet been verified for this initial publication. Review limitations before real-world use.

Issues and pull requests welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

Maintainer: Kim Angelo Tanong (Kim Tanong) — https://kimangelotanong.pages.dev/

[MIT License](LICENSE).
