# Architecture

- `src/model.blood`: typed JSON input, domain records and result contract.
- `src/engine.blood`: pure deterministic domain calculations; no host services.
- `src/main.blood`: bounded file intake, parsing, CLI and serialisation.
- `src/*_tests.blood`: unit, edge-case and JSON interface tests.
- `examples/input.json`: synthetic end-to-end fixture.

Report schema version is 1. Keep stable identifiers; array order is input order and deterministic. The engine never modifies a document, contacts a remote service, makes a legal determination or executes a transaction. Findings report observable or explicitly supplied facts. Exact matches are not evidence of substantive correctness.

The initial algorithms favour simple auditable comparisons. Pairwise scans and reachability loops can cost quadratic or greater time; measure and improve against real workloads before increasing input limits. No hidden shared repository dependency. Domain adapters should be separate from the pure engine.

## Planned extensions
- Original-file digest and independently verified extraction provenance
- Chronology and factual conflict review
- Exhibit and disclosure inventories
- Signed evidence manifests

## v0.2 API

- `advanced`: Evidence-linked chronology, exact quotation verification, byte locations, potential date conflicts and unsupported event screening.
- `mcp`: local stdio; no network server, no tool-side file access, no credentials.
- `package.lock`: release-pinned Blood library sources.

A located quotation is not proof of a claimed event or date. Date conflicts are candidates based on explicit subject labels. Original-file cryptographic provenance, fact inference and court disclosure completeness remain unverified.

## v0.3 architecture

Native custody structure and linkage validation; optional local SHA-256 manifest construction and verification via Python hashlib (not Blood's unaudited crypto). Verify artifact and event bytes; compare with independently retained head via `--expected-head`. `python scripts/custody.py --help`. Includes a Python chronology reference implementation for equivalent-output comparative benchmarking.

Hashes do not prove source authenticity, actor identity, time or an untampered history without an external trusted anchor. Same-name file versions must be retained separately. No digital signatures/notarization.
