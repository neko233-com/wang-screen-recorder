---
name: wang-screen-recorder
description: Build and verify bounded capture session integrations without granting native capture authority.
---

# Agent rules

- Wang 1.0.11 exact official target, `CWANG=0`; current PascalCase, parenthesized controls, strict ownership. No raw pointers, old syntax fallback or external runtime process.
- Keep OS capture authority separate from pure session. Explicit selected-source OS consent and user-visible indicator. No hidden screen, mic, global keyboard capture, credentials, private content publication or automation/injection. Never use user desktop content for tests: synthetic fixtures only.
- Preserve bounded preflight before effects, owner-local generation and detached byte lifetime, no ambient wall clock. Test exact stale/overflow/budget and stop/revoke semantics, all three backends where supported. Distinguish actual provider from pure tests. Normal reviewed main phases, stable tags only verified scopes.

- Current v0.2.0 development adds pause/await restart states8/9 with visible indicator, exact new segment acknowledgement, session-global sequence and adjusted CaptureUs with original source time retained. Stale segments/late times refuse; one old pending frame may drain; revoke wipes. Do not infer actual OS control or permission from pure reports. Immutable v0.1.0 consumers stay pinned until explicitly migrated and separately verified.
