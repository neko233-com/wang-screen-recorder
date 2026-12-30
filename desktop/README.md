# Desktop recorder diagnostic/controller profile

This package is a synthetic, offscreen-only desktop UI stage. The same main recorder implementation is consumed from immutable `wang-screen-recorder` tag `v0.2.0`, commit `750b511f698999c4324fe40831feaa15a700502a`. Paint is the existing `wang-gui` subpackage `drawlist` at stable `drawlist-v0.2.0`, commit `04dbca45702e3a9f7bfe54e6d864028c843f3e98`. Official generated v3 lock `9191bc6efeba7d2dc9b8b657f59243a76a1c0cf4fcf521cd0967335b393e37fc`; no local/remote mixed graph, no duplicate capture/renderer authority, no C tools, no external runtime.

`DesktopSession` delegates the pure base session. It couples explicitly authorized own-app semantic pointer/click/action overlays to recording state. Action IDs are bounded1–8, not raw global keys, text or credentials; sequence/session and exact active segment generation plus relative `CaptureUs` must be monotone. Disable, pause, stop and revoke clear the cue, preserving replay high-water. State and indicator come from the recorder; no fake grant.

`Panel.BuildPanel` creates a fixed 160×100 WGDL offscreen control packet and semantic hits, with three source tabs, synthetic four-color preview, countdown bars, speaker/microphone selections, recording/pause/resume/stop and action overlay indication, plus persistent paused/restart indicator. Real screenshot is visibly disabled and has no hit; no real capture or hidden input. Status/selection input is a **presentation** model only, never OS permission. Bilingual `Panel.Label` text is metadata; no glyphs rendered in this shape-only proof. Native font/atlas, visible window, DPI, real selected source, UI automation, desktop permissions, audio devices, physical pause/resume, hotkey, file export and live streaming are separate stages.

## Actual qualification (desktop profile 0.2.0 development)

Official Wang1.0.11 Apple ARM64 CWANG=0, exact installed clean source tags above. Strict ownership zero diagnostics (321 functions,8 modules). Actual Desktop three and Panel three tests each Source VM/WBC/native (6×3), no skips/unsupported. Explicit restart generation acknowledgement, adjusted source time, stale cue rejection, stop/revoke; pause and waiting keep indicator, old pending delivery remains separate. Offscreen semantic hit/clip and independent full 64,000-byte RGBA reference `scripts/PanelReference.py` verify seven exact scenes at all three backends:

| Scene | RGBA SHA256 |
|---|---|
| Ready | `ae223bed97dfd105042a2501c53aa4675d10e22cddc8e10d06aeb1a98ac5262f` |
| Countdown | `074864e0b87308e8079a07a7a3684db08bb45b56fb15059dbf3e3d572cea1b3f` |
| Recording synthetic cue | `2e58a64fb67bd993f18f76921481a8713ab4eb049bfd13de68e8b3d3b8b36fa1` |
| Paused | `ace8e39ff0d52ef4c688c5b64c11b253b09e7ad6566c7b13756630a86b3d9deb` |
| Await restart | `c51629a3030eb269f08afb8bf91751e011e74f5239dd590ed2fb55c09b87fe79` |
| Resumed without stale cue | `23048049083571c76ceaecf93c19123d76b098ccc32552b14af8f1e9bc212738` |
| Revoked | `ca0b13ce82a145aa65b6d7c361817773526e44615b6e6ad239d0437cd9334165` |

Actual prior `wang run .` diagnostic entry stated native capture unavailable; the current explicit Dev/Release entry below supersedes its invocation. Native tests pass, no separate current native diagnostic CLI claim. Ordinary project entry is required for installed Git package scope; direct file runner refuses. No visible desktop window, physical input, screen/audio capture, GUI glyph quality, other platform or performance claim.

## Explicit synthetic setup, delivered-only telemetry

`Setup.NewSetup(1)` is Dev synthetic selection only. `StageTarget`, `StageAudio`, and `StageCountdown` each require the exact current revision, and Commit validates the base Recorder authority, consumes the selected synthetic target only on success, and returns a session still awaiting explicit application-reported permission. Staging never grants OS permission or opens a capture provider. `Setup.NewSetup(2)` refuses with ProviderUnavailable; other modes also cannot commit. `DesktopStatus` counts only successful detached `Take` frames/raw RGBA bytes and last normalized presentation timestamp (microseconds), with explicit saturation flag and presence bit. These are neither capture elapsed time nor encoder/file size. Pending/dropped frames are not counted until delivered; prior queued frames can drain while paused as before. Indicator/stop/revoke, stale segment input and disabled screenshot behavior remain unchanged.

Actual Wang1.0.11 Mac ARM64 CWANG=0 package strict ownership zero diagnostics (345 functions,10 modules); Setup3 + prior Desktop3 and Panel3 each Source/WBC/native (27), no skips/unsupported. `wang run . -- --dev` explicit synthetic diagnostic RC0; default `wang run .` refuses ProviderUnavailable RC2. No actual native window, OS selection/permission, physical capture/audio/input, glyph rendering or native CLI qualification. Exact existing Recorder0.2 and DrawList0.2 lock unchanged.
