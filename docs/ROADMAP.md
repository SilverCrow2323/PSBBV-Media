<div align="center">

# 🧭 PSBBV MEDIA — THE ROADMAP

**Build the foundations. Prove playback. Then get ambitious.**

<sub>SPDW FACTORY · PROJECT TRACKER</sub>

</div>

## Status legend

- ✅ Implemented and present in this repository
- 🟡 Started; validation or integration remains
- 🔵 Planned
- 🟠 Requires target-device validation
- ⛔ Blocked by a named dependency

## Phase 0 — Product foundation

- [x] Establish the independent PSBBV Media repository.
- [x] Define Core/Media ownership and the built-in Vita integration strategy.
- [x] Define product areas and platform boundaries.
- [x] Define a measured Kodi add-on compatibility vocabulary.
- [x] Add a provisional node manifest.
- [x] Add automated manifest validation against the pinned canonical PSBBV schema copy.
- [ ] Add contribution, security and support policies.

## Phase 1 — Domain foundation

- [x] Bounded typed media-item model and host-tested local catalogue (insert/update/remove/search/favourites/resume position).
- [ ] Collections, source providers and playback-session models.
- [x] Portable catalogue storage codec (explicit little-endian fields; no raw-struct serialization).
- [x] Backend-neutral save/load orchestration with caller-owned workspace and atomic-write callback contract.
- [ ] Provider interfaces with explicit capability declarations.
- [ ] Typed errors and deterministic result handling.
- [x] Host test harness and deterministic catalogue tests.
- [ ] Safe URL, path and credential handling.

## Phase 2 — Catalogue experience

- [ ] Local movie library and metadata.
- [ ] TV shows, seasons, episodes and resume state.
- [x] Search, kind/favourite filters and title/year sorting in the bounded catalogue query API.
- [x] Versioned, bounded catalogue snapshot codec with CRC32 integrity check and transactional restore.
- [ ] Recently viewed and user-facing catalogue controls.
- [ ] Vita filesystem adapter, atomic file replacement and recovery policy.
- [ ] Artwork cache with bounded storage.
- [ ] Empty, loading, unavailable and error states.

## Phase 3 — Network sources

- [ ] M3U/M3U8 parsing for user-provided IPTV playlists.
- [ ] XMLTV EPG parsing and timezone handling.
- [ ] Channel groups, search and programme timeline.
- [ ] Cancellable provider refresh and network recovery.
- [ ] Stream4me feasibility report based on verifiable official interfaces.

## Phase 4 — Playback proof

- [ ] Define the playback backend interface.
- [ ] Inventory VitaSDK-supported playback options and constraints.
- [ ] Build a minimal Vita playback spike.
- [ ] Measure memory, supported codecs, subtitles and seek behavior on hardware.
- [ ] Select backend only after evidence.
- [ ] Implement desktop adapters independently where useful.

## Phase 5 — Add-on ecosystem

- [ ] Build static add-on metadata inspection.
- [ ] Publish per-add-on compatibility reports.
- [ ] Define package integrity and allowlisting policy.
- [ ] Implement only the API subset that can be tested and safely supported.
- [ ] Keep unsupported add-ons clearly labelled; never imply universal Kodi compatibility.

## Phase 6 — PSBBV integration and release

- [ ] Integrate as a built-in PSBBV node using the versioned Node API.
- [ ] Wire host navigation, permissions, lifecycle and cancellation.
- [ ] Validate Core/Media API compatibility in CI.
- [ ] Test on physical Vita and supported desktop targets.
- [ ] Publish reproducible packages, checksums and release notes.

## Release rule

No feature is marked ready because a screen exists or a build passes. Each feature needs tests, documented platform support and a clear failure path. Vita playback additionally requires physical-device evidence.

---

**SPDW FACTORY** · Progress you can verify.

## Evening integration evidence — 2026-11-28

- Verified [Media node validation #46124354774](https://github.com/SilverCrow2323/PSBBV-Media/actions/runs/46124354774) on `400a69b`.
- The manifest/schema validation passed. The separate playback-completion implementation remains in PR #3 and its own host test run.
- Remaining gate: integrate against the Core lifecycle and validate playback state transitions on Vita; no physical playback test is claimed.

## Release readiness verification — 2026-11-28

- Workflow evidence: https://github.com/SilverCrow2323/PSBBV-Media/actions/runs/46179970482.
- The node-identity contract and host catalogue validation passed on `5259421`. This does not prove media decoding/playback on Vita; retain the explicit playback-completion and device integration gates.


## Core contract v1 synchronization — 2026-11-29

- Linked the Media node to PSBBV Core's versioned manifest/lifecycle contract.
- Added identity regression coverage for manifest schema version, Core API version and node semantic version. The pinned schema remains byte-identical to the Core contract copy; media catalog persistence, playback adapters and physical Vita validation remain separate gates.

## 2026-12-01 — node capability and permission boundary

- [x] Document the exact Core/node ownership boundary and the current least-privilege permission allowlist.
- [x] Add a host test for node identity, Vita built-in target, unique capabilities, domain-scoped capability names and reviewed permission scope.
- [x] Run the boundary test in the node's manifest validation workflow.
- [ ] Implement and qualify the built-in Core adapter; keep availability planned until VitaSDK and physical Vita evidence exists.


## 2026-12-01 — federated schema snapshot lock

- [x] Pin the local manifest schema to the shared Core Git blob 847b0c44fb8a36c7f6d7f35db7d0e6d92de5477f.
- [x] Add a host regression that fails if this repository's schema copy drifts from the coordinated snapshot.
- [ ] Update Core and all six nodes together for any future schema revision; keep manifest, API and implementation versions distinct.


## 2026-12-02 — coordinated PSBBV schema snapshot

- [x] Record the coordinated v1 schema snapshot shared by Core and all six capability nodes (Git blob SHA-1: `847b0c44fb8a36c7f6d7f35db7d0e6d92de5477f`).
- [x] Add a standard-library regression test that computes the Git blob identity from the checked-in bytes and fails on local schema drift.
- [ ] When the schema changes, update Core and all six node copies and their expected snapshot digest in one reviewed integration cycle.
- [ ] Complete runtime registration and physical Vita validation separately; schema parity does not prove node implementation readiness.
