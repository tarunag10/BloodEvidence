# BloodEvidence

Evidence intelligence with exact quotation verification and explicit source revisions.

An independent experimental CodeCounsel engineering tool written in [Blood](https://github.com/anomalyco/blood). No LLM, external API, database or network connection is required for analysis.


## v0.3.0 workflow

Native custody structure and linkage validation; optional local SHA-256 manifest construction and verification via Python hashlib (not Blood's unaudited crypto). Verify artifact and event bytes; compare with independently retained head via `--expected-head`. `python scripts/custody.py --help`. Includes a Python chronology reference implementation for equivalent-output comparative benchmarking.

```sh
blood build -o bloodevidence
./bloodevidence pro examples/pro.json
python3 scripts/local_ui.py ./bloodevidence
```

The browser UI binds only to 127.0.0.1, defaults to port 8765, and keeps the exact JSON text including 64-bit integers. It is intentionally a local review interface, not a hosted multi-tenant service. The native MCP server also exposes `pro`; existing `analyze` and `advanced` remain compatible.

### WebAssembly (WASI)

```sh
blood build bloodevidence.wasm.main --target wasm32-wasip1 -o bloodevidence.wasm
node --no-warnings scripts/wasi_run.mjs bloodevidence.wasm < examples/pro.json
```

The stdio-only WASI entry executes the same pure `pro` logic; external file and network adapters remain native/local. Requires a matching wasm-ld and Node.js with WASI support. It is not a browser-native WebAssembly UI.

**Limits:** Hashes do not prove source authenticity, actor identity, time or an untampered history without an external trusted anchor. Same-name file versions must be retained separately. No digital signatures/notarization.

## Implemented in v0.1.0
- Evidence-to-claim links
- Byte-accurate quotation locator
- Missing, ambiguous and mismatched source/quote diagnostics
- Explicit revision identity

## Implemented in v0.2.0

Evidence-linked chronology, exact quotation verification, byte locations, potential date conflicts and unsupported event screening.

The local MCP stdio transport uses upstream Blood MCP packages. The original workflows are `analyze` and `advanced`; v0.3 adds `pro`.

Supply source text/revision and events with explicit dated claims. The output is sorted by supplied ISO dates.

```sh
blood pkg fetch
blood build -o bloodevidence
./bloodevidence advanced examples/advanced.json
./bloodevidence mcp
```

MCP client configuration (set the path to your built binary):

```json
{"mcpServers": {"bloodevidence": {"command": "/absolute/path/bloodevidence", "args": ["mcp"]}}}
```

MCP tools accept one `payload` field containing a JSON-encoded domain input. The resulting text is JSON. See `examples/input.json` and `examples/advanced.json`; use the matching golden reports to verify output.

**Scope:** A located quotation is not proof of a claimed event or date. Date conflicts are candidates based on explicit subject labels. Original-file cryptographic provenance, fact inference and court disclosure completeness remain unverified.

The same binary supports the original v0.1.0 `analyze` input and output unchanged.

## Quick start

Install Blood 0.0.28 and Clang 16+ using the official upstream instructions. The manifest pins the compiler. Then:

```sh
blood check
blood lint
blood test --engine vm
blood test --engine native
blood build -o bloodevidence
./bloodevidence analyze examples/input.json
bash scripts/smoke.sh ./bloodevidence
```

The command reads a caller-supplied UTF-8 JSON file (maximum 1 MiB; regular file, no final-component symlink) and writes a versioned JSON report. The engine limits each top-level record collection to 256 records and reports excess as an input-limit diagnostic. Invalid arguments return 2; invalid input or I/O fails. A report can contain diagnostics even when the command succeeds. Check all diagnostics before relying on results. 

## API

`analyze(Input) -> Report` is the pure Blood engine. `run_json(str)` decodes the input and encodes the report. The public structs in `src/model.blood` define the field names and types. See [input example](examples/input.json) and [architecture](docs/ARCHITECTURE.md).

## Limitations

This is an early preview, not a production legal decision system. Inputs are explicitly structured records or the documented limited extraction inputs; the tool does not infer legal meaning. No performance improvement has been claimed or measured. The Blood compiler is pre-alpha; do not use its unaudited cryptography or TLS in production. Use synthetic or authorised local files; do not commit client material.

## Roadmap
- [ ] Original-file digest and independently verified extraction provenance
- [ ] Chronology and factual conflict review
- [ ] Exhibit and disclosure inventories
- [ ] Signed evidence manifests

## Blood fleet

Part of the [BloodWorks](https://github.com/tarunag10/BloodWorks) Blood fleet — hub README, [catalog](https://github.com/tarunag10/BloodWorks/blob/main/catalog.json) and the generated [verification ledger](https://github.com/tarunag10/BloodWorks/blob/main/docs/FLEET_VERIFICATION.md).

<details>
<summary>All 30 Blood repositories</summary>

- [BloodWorks](https://github.com/tarunag10/BloodWorks) — hub: catalog, ledger, shared packages
- [Blood-AI-Switchboard](https://github.com/tarunag10/Blood-AI-Switchboard)
- [BloodAPI](https://github.com/tarunag10/BloodAPI)
- [BloodAgentOS](https://github.com/tarunag10/BloodAgentOS)
- [BloodBenchmark](https://github.com/tarunag10/BloodBenchmark)
- [BloodBrowser](https://github.com/tarunag10/BloodBrowser)
- [BloodBuild](https://github.com/tarunag10/BloodBuild)
- [BloodCache](https://github.com/tarunag10/BloodCache)
- [BloodCode](https://github.com/tarunag10/BloodCode)
- [BloodContextForge](https://github.com/tarunag10/BloodContextForge)
- [BloodContract](https://github.com/tarunag10/BloodContract)
- [BloodDB](https://github.com/tarunag10/BloodDB)
- [BloodDeploy](https://github.com/tarunag10/BloodDeploy)
- [BloodDocument](https://github.com/tarunag10/BloodDocument)
- [BloodDrive](https://github.com/tarunag10/BloodDrive)
- [BloodEvidence](https://github.com/tarunag10/BloodEvidence)
- [BloodFlow](https://github.com/tarunag10/BloodFlow)
- [BloodGit](https://github.com/tarunag10/BloodGit)
- [BloodInference](https://github.com/tarunag10/BloodInference)
- [BloodLegalLint](https://github.com/tarunag10/BloodLegalLint)
- [BloodObserve](https://github.com/tarunag10/BloodObserve)
- [BloodQueue](https://github.com/tarunag10/BloodQueue)
- [BloodReason](https://github.com/tarunag10/BloodReason)
- [BloodRegulatory](https://github.com/tarunag10/BloodRegulatory)
- [BloodResearch](https://github.com/tarunag10/BloodResearch)
- [BloodStudio](https://github.com/tarunag10/BloodStudio)
- [BloodTerminal](https://github.com/tarunag10/BloodTerminal)
- [BloodTest](https://github.com/tarunag10/BloodTest)
- [BloodTransaction](https://github.com/tarunag10/BloodTransaction)
- [BloodVector](https://github.com/tarunag10/BloodVector)

</details>

## License

MIT. See [LICENSE](LICENSE). This is an independent project, not affiliated with Anomaly.
