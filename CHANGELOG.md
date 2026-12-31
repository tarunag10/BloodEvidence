# Changelog

## 1.0.0

- Toolchain upgraded from Blood 0.0.26 to 0.0.28 (package.lock refreshed to the v0.0.28 pins; no code changes required).
- CI install script pins the checksum-verified 0.0.28 archives; macOS verification timeout raised to absorb runner queue latency.
- Docs/README/AGENTS updated to 0.0.28; Dependabot config added for GitHub Actions.

## 0.3.0

Native custody structure and linkage validation; optional local SHA-256 manifest construction and verification via Python hashlib (not Blood's unaudited crypto). Verify artifact and event bytes; compare with independently retained head via `--expected-head`. `python scripts/custody.py --help`. Includes a Python chronology reference implementation for equivalent-output comparative benchmarking.

- Native and WASI pro entry; local browser interface; SDK and MCP parity.
- Synthetic workflow regression tests, explicit fail-closed bounds and comparative benchmark harness.


## 0.2.0

- Evidence-linked chronology, exact quotation verification, byte locations, potential date conflicts and unsupported event screening.
- Added native MCP stdio, advanced JSON command, fixtures and protocol smoke tests.

## 0.1.0 - initial preview

- Evidence-to-claim links
- Byte-accurate quotation locator
- Missing, ambiguous and mismatched source/quote diagnostics
- Explicit revision identity
