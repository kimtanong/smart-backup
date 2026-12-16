# Smart Backup

[![PyPI version](https://img.shields.io/pypi/v/smart-backup)](https://pypi.org/project/smart-backup/) [![Package checks](https://github.com/kimtanong/smart-backup/actions/workflows/package.yml/badge.svg?branch=main)](https://github.com/kimtanong/smart-backup/actions/workflows/package.yml)

[![Tests](https://github.com/kimtanong/smart-backup/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/kimtanong/smart-backup/actions/workflows/tests.yml)

Create a new local snapshot with a SHA-256 integrity manifest, and verify a snapshot before recovery. Never overwrites an existing snapshot; symlinks and special files are rejected. Not incremental, encrypted, or a replacement for off-site backups. Use a quiescent trusted source; concurrent changes and hostile filesystem races are outside this prototype's scope.

## Install from PyPI

```sh
python -m pip install smart-backup
```

[Public PyPI distribution](https://pypi.org/project/smart-backup/) · Initial published version: 0.2.0.

## Try it in a minute

In a new empty working directory, try a disposable snapshot:

```sh
mkdir source
printf 'example\n' > source/example.txt
smart-backup create source snapshot-001
smart-backup verify snapshot-001
```

The verification result should report empty `missing`, `extra`, and `changed` lists. Use a new destination; existing snapshots are never overwritten.

## Install from source

From a cloned repository in a virtual environment:

```sh
python -m pip install .
smart-backup create ./source ./snapshot-001
smart-backup verify ./snapshot-001
```

Versioned distributions are available from [GitHub Releases](https://github.com/kimtanong/smart-backup/releases) after package checks succeed.

## Usage

Python 3.9+; standard library only.

```sh
python backup.py create ./source ./snapshot-001
python backup.py verify ./snapshot-001
```

## Development

Run `python -m unittest -v`. CI runs the unit tests on Python 3.11, 3.12 and 3.14; see the live status badge above. Verification rejects malformed manifests, duplicate paths, invalid SHA-256 values, and non-regular manifest files. The manifest is not a signature; an attacker who can rewrite both data and manifest is outside the integrity model. Review limitations before real-world use.

Issues and pull requests welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

Maintainer: Kim Angelo Tanong (Kim Tanong) — https://kimangelotanong.pages.dev/

[MIT License](LICENSE).
