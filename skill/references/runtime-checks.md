# Runtime checks for Three.js edits and game assets

Use the relevant parts for the requested change. A logo edit usually needs matched views and a check of adjacent surfaces. A scene optimization needs a timing baseline, the same route after the change, and evidence that gameplay and appearance survived.

## Establish a baseline

Record the build, asset version and expected change. Prefer the project's capture and profiling tools. For existing assets, capture the current version before editing or reproduce it in an isolated checkout. Without a comparable baseline, report current measurements and leave improvement unverified.

For each target, fill a separate row. Copy actual project limits and identify estimates. If none exist, record observations and propose goals without inventing pass criteria.

| Target and evidence | Settings | Asset and population | Whole frame | Timing |
|---|---|---|---|---|
| Desktop hardware, browser and GPU | viewport, pixel ratio, effects | triangles per asset, visible copies, unique materials, textures and sizes | calls and triangles across passes | target and observed median, p95 and worst frame interval in ms |
| Mobile hardware, model and browser | orientation, viewport, pixel ratio, quality mode | same measures at mobile settings | same frame scope | device-specific target and observations |

- Use the actual target devices where available. Record emulated viewports and software rendering separately. Emulation can check framing and touch layout. Leave physical mobile performance unverified until measured on hardware.
- Count shared resources once for the inventory. Record texture dimensions, formats, mipmaps and estimated resident bytes when relevant. Distinguish transfer size, estimated GPU storage and measured memory. A texture count alone gives no byte estimate.
- With [WebGLRenderer](https://threejs.org/docs/pages/WebGLRenderer.html), check how the app resets `renderer.info`. For multiple passes, coordinate with the existing loop, disable automatic resets if needed, reset once at the frame boundary and read `info.render.calls` and `triangles` after the final pass. Restore the original instrumentation. Check the actual renderer and version before using these names.

## Compare the same workload

1. Fix the camera route, content, seed, settings and input sequence. Separate initial load and shader compilation from warmed runs. Keep the tab active. Capture timing without screenshot overhead.
2. Measure a typical view and a busy one while stationary. Separately replay movement using normal controls. Include fast turns, crossing a doorway or visibility boundary, and a relevant interaction such as riding a lift. Traverse both directions. Inspect transitions for missing geometry, popping, stalls, lost picking and collision changes.
3. Report sample size, median, p95, maximum and where spikes occurred per route and device. A frame interval measures presentation cadence approximately. Label CPU submission time and GPU timer results separately. Compare like metrics and units. Repeat close results with alternating build order and keep failures. Do not pool away a slow route or device.
4. Compare against the agreed scope of each limit. Report a stationary pass and a moving failure separately. Fewer calls alone cannot establish faster frames. If a tradeoff misses a requirement, rework or revert your change in isolation and retain the evidence.

## Choose an optimization from measurements

| Observed problem | Candidate change | Recheck |
|---|---|---|
| Many repeated meshes sharing geometry and material | Use [InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html) in spatial groups. Update bounds after transforms. | Culling at group edges, per-instance picking, colors, shadows and edits |
| Many static parts with compatible attributes and one material | [Merge geometry](https://threejs.org/manual/en/optimize-lots-of-objects.html) within a visibility region after baking local transforms. Keep moving and interactive parts independent. | Actual calls including material groups, bounds, picking and collision IDs |
| Hidden rooms still render | Try conservative room or cell visibility with overlap near boundaries. Keep simulation separate. | Doorways, windows, mirrors, shadows, rapid turns and return trips |
| Distant detail dominates triangle cost | Try [LOD](https://threejs.org/docs/pages/LOD.html) with hysteresis and stable collision proxies. | Silhouette, shadows, transitions from both directions and close views |
| Texture pressure or excessive pixel cost | Test shared or right-sized textures, then isolate resolution, shadow or post-processing cost one change at a time. | Decal legibility, seams, memory, frame time and quality at each target setting |

Remeasure after each meaningful change. Report any quality reduction. Keep approved settings for the primary comparison.

## Automated visual comparisons

Capture pairs at the same camera transform, projection, resolution, pixel ratio, lighting, animation time, state and color settings. Include the changed feature and an unaffected view. Check render readiness and freshness independently. Repeat the baseline to characterize noise. Freeze dynamic UI where possible and disclose any excluded area. If state cannot be matched, recapture or label the comparison inconclusive.

Use the project's image tests first. Otherwise the optional [compare_views.py](../scripts/compare_views.py) helper uses Python 3 and Pillow. Run from the skill folder on matched PNGs, once per pair, with a fresh output path.

```sh
python scripts/compare_views.py before.png after.png changes.png
```

The helper reports the share and bounding box of pixels where any RGBA channel differs by more than `--tolerance` (default 0). White marks changes. It compares raw channels, including RGB under transparency. The optional `--max-percent` enforces an agreed changed-pixel limit. Keep thresholds fixed and preserve the original pair and diff. Without Pillow or an equivalent, inspect paired images manually and label automation unrun.

Inspect the diff alongside both originals at full size. Distinguish intended edits from collateral changes. A small cluster can hide a missing handle or logo. An empty diff on an expected visible change warrants checking the loaded revision and camera. Image agreement cannot prove movement, collision, reference accuracy or user approval.
