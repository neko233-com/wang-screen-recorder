# Desktop recorder diagnostic/controller profile

This package is a synthetic, offscreen-only desktop UI stage. The same main recorder implementation is consumed from immutable `wang-screen-recorder` tag `v0.1.0`, commit `f73e5fb9b2a76a49a72a0590ae218b34b2e47553`. Paint is the existing `wang-gui` subpackage `drawlist` at stable `drawlist-v0.2.0`, commit `04dbca45702e3a9f7bfe54e6d864028c843f3e98`. Official generated v3 lock `0a365615dad5b1237a3e763747da53950be63c9f24c49edeb19123d5c9d87526`; no local/remote mixed graph, no duplicate capture/renderer authority, no C tools, no external runtime.

`DesktopSession` delegates the pure base session. It couples explicitly authorized own-app semantic pointer/click/action overlays to recording state. Action IDs are bounded1–8, not raw global keys, text or credentials; sequence/generation and relative `CaptureUs` must be monotone. Disable, stop and revoke clear the cue, preserving replay high-water. State and indicator come from the recorder; no fake grant.

`Panel.BuildPanel` creates a fixed 160×100 WGDL offscreen control packet and semantic hits, with three source tabs, synthetic four-color preview, countdown bars, speaker/microphone selections, recording/stop and action overlay indication. Real screenshot is visibly disabled and has no hit; no real capture or hidden input. Status/selection input is a **presentation** model only, never OS permission. Bilingual `Panel.Label` text is metadata; no glyphs rendered in this shape-only proof. Native font/atlas, visible window, DPI, real selected source, UI automation, desktop permissions, audio devices, pause/resume, hotkey, file export and live streaming are separate stages.

## Actual qualification

Official Wang1.0.11 Apple ARM64 CWANG=0, exact installed clean source tags above. Strict ownership zero diagnostics (314 functions, 8 modules). Actual Desktop two and Panel two tests each Source VM/WBC/native (4×3), no skips/unsupported. Exact selected hit IDs, half-open edge/no screenshot hit, countdown state, clipped cursor cue at edge, disabled/revoked behavior, previous detached pixel retention and insufficient render budget refusal. Independent direct integer `scripts/PanelReference.py` computes all 64,000 RGBA bytes (no WGDL parser or renderer reuse) for four scenes, each exact SHA verified in every backend:

| Scene | RGBA SHA256 |
|---|---|
| Ready | `ae223bed97dfd105042a2501c53aa4675d10e22cddc8e10d06aeb1a98ac5262f` |
| Countdown | `074864e0b87308e8079a07a7a3684db08bb45b56fb15059dbf3e3d572cea1b3f` |
| Recording synthetic cue | `b73459e437759f2e67f4b703e0fa2a24aee794e89a054841ee4393d8255b2ae1` |
| Revoked | `ca0b13ce82a145aa65b6d7c361817773526e44615b6e6ad239d0437cd9334165` |

Actual diagnostic entry also passes `wang run .` and native `wang build .`/launch with byte-identical stdout SHA256 `853c5e6bf5d1e9c9fece2fa8d66f714724dbf613d6acb517c1948aeb1abc43e9`, stating native capture unavailable. No visible desktop window, physical input, screen/audio capture, GUI glyph quality, other platform or performance claim.
