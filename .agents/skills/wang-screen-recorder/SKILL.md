---
name: wang-screen-recorder
description: Build and verify bounded capture session integrations without granting native capture authority.
---

# Agent rules

- Wang 1.0.11 exact official target, `CWANG=0`; current PascalCase, parenthesized controls, strict ownership. No raw pointers, old syntax fallback or external runtime process.
- Keep OS capture authority separate from pure session. Explicit selected-source OS consent and user-visible indicator. No hidden screen, mic, global keyboard capture, credentials, private content publication or automation/injection. Never use user desktop content for tests: synthetic fixtures only.
- Preserve bounded preflight before effects, owner-local generation and detached byte lifetime, no ambient wall clock. Test exact stale/overflow/budget and stop/revoke semantics, all three backends where supported. Distinguish actual provider from pure tests. Normal reviewed main phases, stable tags only verified scopes.

- Stable v0.2.0 source-only adds pause/await restart states8/9 with visible indicator, exact new segment acknowledgement, session-global sequence and adjusted CaptureUs with original source time retained. Stale segments/late times refuse; one old pending frame may drain; revoke wipes. Do not infer actual OS control or permission from pure reports. Immutable v0.1.0 consumers stay pinned until explicitly migrated and separately verified.

- Desktop profile 0.2.0 development explicitly pins stable Recorder v0.2.0 plus stable Paint drawlist-v0.2.0; exact generated lock, current official Wang1.0.11 Mac strict321/8 and 6 each VM/WBC/native. Synthetic offscreen action controls only, pause/restart indicator persists, exact segment-bound app cue revoked on pause/stop/revoke; no physical capture/window/input or glyph rendering.

- `desktop/snapshot` is separate exact stable Recorder0.2 + Image0.4 graph, explicit caller-owned delivered frame/crop only, bounded PNG and optional explicit atomic-new ASCII leaf save. Public fields are not authentic capture authority; no ambient acquisition, upload, overwrite or user desktop. Actual Mac strict432/20 and synthetic2×3 same86B PNG with independent CRC/zlib/RGBA. Keep existing synthetic screenshot button disabled until real authorized source provider supplies frames.
