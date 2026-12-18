# M_Engine

<!-- M-PROJECT-UPDATE:BEGIN -->
<img src="apps/live_adjustments/icon.png" alt="M_Engine launcher icon" width="144" />

## Latest project update — 2026-12-18

The approved HD icon was qualified in source 0.9.30; central 0.9.31 uses native-size artwork. Original engine functions and controller protections remain unchanged. New upstream changes are not promoted before review.

[Approved HD icon master](https://github.com/nunovelasco-creator/M_STORE/blob/main/branding/hd-352/M_Engine.png) · [Source history](https://github.com/nunovelasco-creator/M_Engine/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Engine/releases)
<!-- M-PROJECT-UPDATE:END -->


<!-- M-DISTRIBUTION:BEGIN -->
## M_STORE distribution

**Status checked on 2026-12-18:** **M_Engine 0.9.31** is present in the central catalog (installation ID `live_adjustments`). Available — physical validation pending. The central package version may differ from the source release; catalog inclusion does not itself establish physical validation.

[Current catalog](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Sync status](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

The live catalog takes precedence over this dated snapshot.
<!-- M-DISTRIBUTION:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_Engine — adaptation of the original project

**Upstream:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [accepted baseline 9a04014fa14f](https://github.com/cauliflowermossgrape/idrive7-apps/commit/9a04014fa14f5d160dc7649cf026c658d76ae140)

**M-specific changes:** Custom name and icon. Transparent margin for native focus; original layout, logic and functions preserved.

**Installing the M edition:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status). Do not install the original edition with the same ID at the same time.

### Original description and screenshots

> Original screenshots and instructions describe the upstream project; they do not establish identical M layouts or physical validation.

- **Engine Config** — Live engine tweaks as tabs, starting with **Exhaust Flap**: Open the flap, Close it, hand control back to the car (OEM) or let it follow the driving mode (**Drive mode**: Sport open, Comfort / Adaptive OEM, Eco Pro closed, on every change), shown on the rear silencer with the flap's butterfly turning in the right tailpipe and the big state word. Open / Close are sent again every 15 s (*Hold*, the DME lets a tester's command go after ~20 s), and Close is handed back to the car above a set engine speed (*Close: hand back above*, 4,000 rpm by default) or without a live engine speed. **Safe by default** — the *Exhaust Flap* setting ships **Disarmed** (simulated, touches nothing); set it to **Armed** only after you have validated the command on your own car. When armed and a matching DME is detected, it drives the electric exhaust flap over the car's own diagnostic link (UDS `2F 60FD` "EL_AGK", Bosch MG1 / DME8 as used by B48 / B58 / S58 on MGU ID7; OPEN 10 %, CLOSE 90 %, OEM hands control back and the DME self-times the override in ~20 s). The command was confirmed on a real car; other DME variants are unverified, so each owner arms it themselves. **Tuned DME (experimental):** pick the tuning software the car runs in Settings (*Tuning software*: Off, BM3, MHD; ships Off, which sends nothing) and its tabs appear: **BM3** — Engine Map 1–4 and Burbles (written to the DME's memory and confirmed by read-back, only after the BM3 CustomROM is identified) and Active Sound (ASD on / off); **MHD** — Engine Map 1–4 and Max Cooling (each press counts when the DME echoes it). Other tuning software can be added (see the app's README). **xDrive (experimental, ships Off):** switches xDrive off until the next ignition cycle through the DSC's own `LMV_FUNKTION` job (issue #28). It only works with the engine off, in P, parking brake on, stationary, and needs two presses. The DSC reports AWD / RWD once the engine runs, and the ignition cycle brings xDrive back. **xDrive live** (read only, on an xDrive car or with the xDrive setting): the front / rear split, each wheel's slip, the front axle against the rear, steering wheel, yaw rate and g.

![Original live_adjustments screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/9a04014fa14f5d160dc7649cf026c658d76ae140/docs/screens/live_adjustments.png)

![Original live_adjustments screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/9a04014fa14f5d160dc7649cf026c658d76ae140/docs/screens/live_adjustments_closed.png)

![Original live_adjustments screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/9a04014fa14f5d160dc7649cf026c658d76ae140/docs/screens/live_adjustments_map.png)

[Full original documentation and instructions](docs/upstream/README.md) · [Original license](docs/upstream/LICENSE.original)
[Original project manual and full gallery](docs/upstream/PROJECT-README.md)
[Latest original documentation — not necessarily integrated](docs/upstream/LATEST-ORIGINAL.md)

<!-- M-UPSTREAM-DOCS:END -->

<!-- M-DOCS:BEGIN -->
## Current status

> Automatically generated from source, releases and catalog. This does not imply physical MGU validation. The descriptive sections below preserve project history.

- **Latest change on main:** [9ae7425d](https://github.com/nunovelasco-creator/M_Engine/commit/9ae7425d4e54437ce6b9cf12580f89673b7074a9) — 2026-12-18
- **Code and history:** [Commits](https://github.com/nunovelasco-creator/M_Engine/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Engine/releases) · [Tests / Actions](https://github.com/nunovelasco-creator/M_Engine/actions)
- **Recorded upstream baseline:** [9a04014f](https://github.com/cauliflowermossgrape/idrive7-apps/commit/9a04014fa14f5d160dc7649cf026c658d76ae140)

### Source versions

| Component | Version | Source |
|---|---|---|
| M&#95;Engine | 0.9.30 | [Manifest](https://github.com/nunovelasco-creator/M_Engine/blob/main/apps/live_adjustments/app.json) |

### Recent releases

- [v0.9.30](https://github.com/nunovelasco-creator/M_Engine/releases/tag/v0.9.30) — 2026-12-17
- [v0.9.29](https://github.com/nunovelasco-creator/M_Engine/releases/tag/v0.9.29) — 2026-12-17
- [v0.9.28](https://github.com/nunovelasco-creator/M_Engine/releases/tag/v0.9.28) — 2026-12-17
- [Installation catalog](https://github.com/nunovelasco-creator/M_Engine/releases/tag/catalog)
- [See versions actually available in M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status)

### Recent changes

- [9ae7425d](https://github.com/nunovelasco-creator/M_Engine/commit/9ae7425d4e54437ce6b9cf12580f89673b7074a9) · 2026-12-18 — docs: mirror original application documentation
- [0ee15974](https://github.com/nunovelasco-creator/M_Engine/commit/0ee1597492b8201b7892d04dfd5f2110443d057b) · 2026-12-17 — docs: mirror original application documentation
- [0ac6d06a](https://github.com/nunovelasco-creator/M_Engine/commit/0ac6d06aec3bcc6da25333828468b26dc963cd85) · 2026-12-17 — Qualify approved HD icon as new immutable 0.9.30 package
- [3d85115d](https://github.com/nunovelasco-creator/M_Engine/commit/3d85115dfab5eac99dd79ecf4e33091c9ea62a6a) · 2026-12-17 — Integrate approved M&#95;STORE HD 352px launcher icon
- [46b9b68a](https://github.com/nunovelasco-creator/M_Engine/commit/46b9b68a9e9d554a4bd8318103ba0607cc6056b4) · 2026-12-17 — Apply approved premium launcher icon &#40;0.9.29&#41;
- [3201793a](https://github.com/nunovelasco-creator/M_Engine/commit/3201793a4e1abb10e5477e5b41d1d26106d51f5d) · 2026-12-17 — Qualify upstream 9a04014fa14f5d160dc7649cf026c658d76ae140 as M&#95;Engine 0.9.28
- [0940e0db](https://github.com/nunovelasco-creator/M_Engine/commit/0940e0dbef87c0a5f6a144bcf8d00c0ddb388d53) · 2026-12-17 — docs: mirror original application documentation
- [bb8d2d1c](https://github.com/nunovelasco-creator/M_Engine/commit/bb8d2d1cf8d4ae2dfc022af76e9dc62c386b8815) · 2026-12-17 — Initialize M&#95;Engine approved branding and pinned upstream qualification

<!-- M-DOCS:END -->

Independent adaptation of Engine Config for BMW MGU, intended for [M_STORE](https://github.com/nunovelasco-creator/M_STORE).

**Historical baseline:** Initial candidate 0.9.28 preceded the qualified releases. See the current distribution snapshot above. Physical compatibility remains unverified.

- Original project: [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps/tree/9a04014fa14f5d160dc7649cf026c658d76ae140/apps/live_adjustments), candidate upstream version 0.9.27.
- Technical ID: `live_adjustments`. Do not install alongside the original edition.
- Local changes: M_Engine name, approved icon (140 × 140 with transparent focus margin), and package version only. Original logic, layout, interlocks, restrictions and attribution are preserved by design and subject to verification.
- Dependencies: `idrive7-renderd >= 2.1.18`, `mgu-inputgate >= 1.1.0`. Central distribution requires runtime qualification and package integrity checks.
- Upstream checks every 12 hours; English-only documentation. Previous eligible releases retained; incompatible changes blocked.
- Vehicle-control functions are hardware and tuning-profile dependent. Original restrictions must remain intact; physical validation pending.

[Original instructions](https://github.com/cauliflowermossgrape/idrive7-apps/blob/9a04014fa14f5d160dc7649cf026c658d76ae140/apps/live_adjustments/README.md) · [Integration tracking](https://github.com/nunovelasco-creator/M_STORE/issues/6) · [M_STORE policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)
