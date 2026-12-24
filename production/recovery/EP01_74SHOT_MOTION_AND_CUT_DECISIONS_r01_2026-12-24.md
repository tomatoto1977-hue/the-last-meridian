# EP01 — 74-shot Motion & Cut Decision Register r01
Date: 2026-12-24
Branch: feat/ep01-production-foundation
Authority: EP01 screenplay v0.4.1 and EP01 74-shot conform map v0.3 (symbol hold); picture-first assembly EDL r01.
Status: EDITORIAL PLAN ONLY — not a rendered animatic or master.

## Purpose
Translate the canonical 74-shot EDL into conservative, executable still-to-motion instructions. This register does not approve any source image, clear rights, invent story facts, or authorize voice production. It is designed to move picture assembly forward while preserving the user's audio-last instruction.

## Global edit rules
- Timeline: 17:00 total; use the exact EDL in/out and shot durations.
- Frame: 16:9, 1920×1080 delivery canvas; protect source aspect ratios with controlled crop/letterbox, never stretch.
- Default transition: straight cut. Use a short dissolve only where the screenplay explicitly implies a temporal transition; do not add decorative transitions.
- Motion is restrained. Do not animate faces, lips, clocks, UI text, or story clues with generative interpolation.
- For stills, use only a slow 2–3% scale/position move when geometry supports it. If it does not, use a locked-off hold.
- No readable UI/text is accepted from generated image pixels. Typeset controlled graphics separately and proofread.
- Until character reference sheets are approved, character coverage must remain anonymous, rear/profile/silhouette or prop-only; no face lock is assumed.
- Preserve every designed silence. No temp voice, no substitute voice, no SRT/VTT timing before final narration.
- Candidate source selection must be separately rights-checked and creator-approved before master use.

## Shot-by-shot motion and cut decisions
| Shot | Canonical time | Story beat | Framing | Source camera direction | Motion / editorial treatment | Asset class | Graphics treatment | Sound gate |
|---|---|---|---|---|---|---|---|---|


## Release gates — unchanged
1. Resolve source selection for all 74 shots; exact PNG SHA-256, origin/model/license and rights evidence recorded.
2. Resolve all sequence continuity issues and rebuild controlled UI/text plates.
3. Creator approves all shot visuals and character identity references.
4. Assemble and export silent picture review cut; verify exact 17:00 timing, frame rate, aspect, full decode and shot boundaries.
5. Add only rights-cleared/original BGM and SFX; preserve scripted silence.
6. Prepare Japanese subtitle style/text; time only against approved final narration.
7. Insert English narration/dialogue via JP Narrator Studio last; no voice candidate is approved yet.
8. Final mix/export, SHA-256, full decode, complete listening, subtitle sync, iPhone playback/seek QA, then creator acceptance.

## Evidence and limitations
- Readiness audit r02 records 74/74 shot IDs with at least one local still candidate, but 0 rights-cleared, 0 creator-approved, 0 master-eligible.
- No current-session audio assets or timed SRT/VTT were verified.
- This file is a shot-specific motion/cut decision register, not evidence of completed motion, picture edit, soundtrack, or master.
- Source EDL: production/recovery/EP01_PICTURE_FIRST_ASSEMBLY_EDL_r01_2026-12-24.md
- Readiness audit: production/recovery/EP01_MASTER_READINESS_AUDIT_r02_2026-12-24.md
