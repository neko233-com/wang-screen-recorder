---
name: wang-screen-recorder
description: Build and verify bounded capture session integrations without granting native capture authority.
---

# Agent rules

- Wang 1.0.11 exact official target, `CWANG=0`; current PascalCase, parenthesized controls, strict ownership. No raw pointers, old syntax fallback or external runtime process.
- Keep OS capture authority separate from pure session. Explicit selected-source OS consent and user-visible indicator. No hidden screen, mic, global keyboard capture, credentials, private content publication or automation/injection. Never use user desktop content for tests: synthetic fixtures only.
- Preserve bounded preflight before effects, owner-local generation and detached byte lifetime, no ambient wall clock. Test exact stale/overflow/budget and stop/revoke semantics, all three backends where supported. Distinguish actual provider from pure tests. Normal reviewed main phases, stable tags only verified scopes.
