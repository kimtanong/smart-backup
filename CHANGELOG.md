# v0.2.1 — Manifest validation

- Reject malformed manifests, duplicate keys, invalid relative paths, and invalid SHA-256 values.
- Reject non-regular manifest files before reading them.
- Add regression tests for invalid manifests, FIFOs, and empty snapshots.

---

# v0.2.0 — Installable package preview

- Installable CLI and importable snapshot functions.
- Build, distribution checks and installed-wheel roundtrip test.
- Trusted Publisher workflow with registration gate; PyPI publication pending.

---

# v0.1.0 — Initial preview

Local snapshot creation, SHA-256 integrity verification, tamper detection and overwrite protection.

- MIT licensed source and contributor documentation.
- Automated tests on Python 3.11, 3.12 and 3.14.
- Initial preview for community evaluation; review README limitations before operational use.

Source archives are available from the release page.
