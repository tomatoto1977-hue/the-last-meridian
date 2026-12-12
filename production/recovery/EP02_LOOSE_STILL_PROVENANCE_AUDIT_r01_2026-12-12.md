# THE LAST MERIDIAN — EP02 loose-still provenance audit r01

Date: 2026-12-12 JST  
Branch target: `feat/ep01-production-foundation`  
Status: visual inventory / candidate relevance only; NOT shot approval, continuity approval, or rights clearance.

## Scope and method

Reviewed the loose PNG stills present in the current working runtime and compared their visible content with the EP02 screenplay v0.1 and 61-shot breakdown v0.1. SHA-256, byte size, and pixel dimensions were recorded. This is a local-runtime inventory only; it does not prove that these are the only remote copies or establish their original generation prompts, dates, or rights.

## Potentially relevant stills

| Local file | Visible content | Plausible screenplay relation | Disposition |
|---|---|---|---|
| `a_cinematic_photorealistic_moody_dusk_exterior_s.png` | Exterior institutional building in blue-hour/rain; one distant figure | SQ01-SH003 exterior establishing candidate | Candidate only. Building/signage/architecture not approved; figure identity and scale not established. Compare to EP01 master before reuse. |
| `a_cinematic_close_up_of_an_industrial_metal_door_l.png` | Close view of metal door latch/hardware | SQ01-SH005 or SQ02-SH004 visual subject candidate | Candidate only. Does not prove same annex door, service panel, clean screws, or continuity. |
| `a_cinematic_close_up_macro_still_life_on_a_dark_t.png` | Two metal washers and pencil on dark surface | SQ04-SH001 prop-establish candidate | Candidate only. Does not show the first washer's movement, unstable stop, or second-washer result. |
| `a_close_up_macro_still_life_scene_on_a_flat_sligh.png` | One washer and pencil on light surface | SQ04-SH001 alternate prop-establish candidate | Candidate only; visibly different surface/lighting from the two-washer image. Do not intercut as same setup without matching. |
| `a_cinematic_close_up_scene_of_two_people_s_hands_a.png` | Multiple cropped hands/wrists, dark sleeves | SQ06 wrist/hand detail candidate | HOLD for character/gesture continuity. More than one pair of hands is visible; cannot assign which hand belongs to Aria or Nova, and no gesture meaning is established. |
| `a_cinematic_moody_industrial_corridor_interior_wi.png` | Bare industrial corridor, dust/light shaft | SQ03/SQ05/SQ08/SQ09 corridor environment candidate | HOLD. Architecture/materials differ from the archive-shelved corridor candidates; EP01 visual reference unavailable. |
| `a_cinematic_moody_industrial_corridor_archives_ha.png` | Archive-shelved corridor, central vanishing point | SQ03/SQ05/SQ08/SQ09 corridor environment candidate | HOLD. Conflicts in shelving, width/depth, lamp placement and floor reflection with other corridor images; do not claim same location. |
| `a_cinematic_moody_photorealistic_corridor_archiv.png` | Archive corridor with distant silhouette and warm practical light | SQ05 distant silhouette environment candidate | HOLD. Silhouette must not define Nova's age/build/costume; corridor continuity not proven. |
| `a_cinematic_photoreal_moody_dim_industrial_works.png` | Composite of terminal and map panels | SQ10/SQ11 subject reference only | Excluded from shot coverage: diptych/composite, not a single camera take; UI/map text must be editor-authored and proofread. |
| `a_cinematic_photorealistic_diptych_composite_two.png` | Composite of terminal and map panels | SQ10/SQ11 subject reference only | Excluded from shot coverage for same reason; not a single shot. |

## Technical identity

| File | Dimensions | Bytes | SHA-256 |
|---|---:|---:|---|
| `a_cinematic_photorealistic_moody_dusk_exterior_s.png` | 1672×941 | 2,102,569 | `3ab6b5ace27ef825a6c0b5ed063f61e4202f80b35e5806144f664276a8635d` |
| `a_cinematic_close_up_of_an_industrial_metal_door_l.png` | 1672×941 | 2,011,151 | `63c1250a17759bce56308829b0d420759fc08d56e6d9ec1305b367e98897880c` |
| `a_cinematic_close_up_macro_still_life_on_a_dark_t.png` | 1672×941 | 1,992,962 | `3a0056ad777b0b513b9e0415747bea343c4d306201469b4d5307fef5deba0cd5` |
| `a_close_up_macro_still_life_scene_on_a_flat_sligh.png` | 1672×941 | 1,775,558 | `ae1e71042a789b752f53d26808336603bfbf5e144b69b0f05380be809156a90a` |
| `a_cinematic_close_up_scene_of_two_people_s_hands_a.png` | 1672×941 | 1,716,285 | `6dc8f99428e8c787e4366a51dce395238ec52449127e5bae348837d7fd8cd257` |
| `a_cinematic_moody_industrial_corridor_interior_wi.png` | 1672×941 | 2,207,332 | `be7c3f707e5e9edebbf681c5053b9b08227e69fd70758b3bb58408dfd6da8a73` |
| `a_cinematic_moody_industrial_corridor_archives_ha.png` | 1672×941 | 1,847,712 | `236d827f47525155f2e57b323b618f4b2bb440f7043b78aaf00ba1cfcb63c3d5` |
| `a_cinematic_moody_photorealistic_corridor_archiv.png` | 1672×941 | 1,732,127 | `dfc9cb4a7694db4d66532c30b32c281bb1ad1137f0e291ce1d498b82ea8eb10a` |
| `a_cinematic_photoreal_moody_dim_industrial_works.png` | 1672×941 | 2,042,569 | `351d3d7203448e88a214a1f4176404cb5ee43d49ffa314c4507f3fca55c3ee86` |
| `a_cinematic_photorealistic_diptych_composite_two.png` | 1671×941 | 1,986,285 | `a6ea6dfd00db2486d5263baf9d5e4228dbaa6edbb3f98b7a022ba903fd5190bc` |

## Result

- Ten loose stills inspected; six are potentially useful subject references, three corridor variants remain continuity HOLD, and two composite images are excluded from individual-shot coverage.
- No additional still is promoted to a verified unique shot ID. The asset map remains unchanged until a unique match and source provenance can be demonstrated.
- This audit does not resolve the missing SQ03 paper-strip boundary test, SQ04 two-washer action/result, SQ06 hand ownership/gesture continuity, SQ07 motion changes, EP01 visual master recovery, approved audio, or the 17-minute assembly.

## Next production action

Recover original source/provenance and EP01 approved master; compare corridor/door/exterior references; then generate or retrieve missing shot assets in screenplay order. Keep provisional images as candidates only. Do not add invented UI text, character identity, or unapproved visual canon.

No merge, deployment, GitHub Actions, paid generation, credential use, or publication.
