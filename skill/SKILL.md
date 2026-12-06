---
name: 3d-workflow
description: Build, refine, optimize and verify procedural Three.js models and scenes. Use for new models from art or text, focused edits to existing assets, and game-ready performance or visual regression work on walkable or rideable scenes.
---

# 3D workflow (v0.6)

The original workflow drew on 16 projects and a four-run pilot of v0.3. The v0.6 additions are working guidance, pending broader evaluation. Deliver in Three.js, with Blender as an optional helper (section 3). Blender-only work, CAD, 3D printing and image-to-3D services are outside this skill.

Rule IDs (R001…) point to `rules/` in the source repo, where each rule has its evidence. Technical gotchas are in `references/threejs-pitfalls.md`; read it before writing geometry or browser checks.

## 1. Choose the scope before building

**Existing model or scene, bounded change (R014).** Read the brief, project decisions and current asset first. Reuse approved scale, art, cameras, controls and budgets. Identify the intended change and what must stay fixed. Capture a baseline before edits when possible. Proceed directly to sections 3–6 for the affected parts, skipping fresh intake, concept approval and a whole-model blockout. For a performance pass or visual comparison, read [the runtime checks](references/runtime-checks.md) before changing code. For review only, leave the asset unchanged.

If the edit changes structure, movement, style or deliverables, revisit only the affected decisions and compare a simple layout where needed. Ask together about unresolved choices that materially affect the result. If the asset is missing, locate it or ask for it before treating an edit as a new build.

### New model or full redesign (R004)

**This is a hard stop.** Your first reply is the intake message. Don't generate images, write code or build a blockout until the user answers, even when running autonomously. Proceed on defaults only if the user replies "defaults" or the brief already answers every question below. In the pilot, a run that skipped this delivered a boat without the bathroom, canopy and interior stairs the user wanted, and needed a correction round.

A brief that names some rooms or parts doesn't say the others aren't wanted. "Bedroom, galley and roof deck" leaves open whether there's a bathroom. Ask; don't treat "not mentioned" as "not wanted".

Ask the ones that apply in **one short message**, offering a sensible default for each so the user can just say "defaults":

1. **Deliverables:** concept sheet, viewable model, exported GLB, walkable/rideable game asset, website/video? List them back (R003).
2. **Art style:** realistic/PBR, stylised, toon/cel, low-poly, or match the reference exactly? Never pick one silently.
3. **Detail level and budget:** hero asset or background prop? For game use, identify target devices, expected copies, asset and scene limits, and frame-time goals (R009, R015). Reuse project targets. If unknown, propose measuring a baseline first.
4. **Interior:** exterior only, or a modeled interior? If modeled, should avatars walk, sit or lie in it? Working doors, hatches, lifts, windows you can see through?
5. **Use and movement:** static, drivable, flyable, wearable? What constrains motion (rails, water, roads, free flight)? (R007)
6. **Scale and fidelity:** real dimensions or a scale reference; avatar height if walkable (default 2 m tall, 0.6 m wide). Is the target a visual likeness or a measured 1:1 replica? Without published dimensions, only a visual likeness can be verified, so say so.
7. **References:** which images are authoritative, in what priority, and which views they show (R002).
8. **Anything else it should have:** other rooms, fixtures or features the brief didn't name (bathroom, storage, canopy, lights), and any text or logos that must be exact.

Then apply **ask / assume / mark**:
- **Ask** when the answer changes the structure (interior or not, deck count, movement type, export format).
- **Assume and state it** when cheap to change later (colours, minor trim).
- **Mark as inferred** anything the references cannot show (unseen sides, internal depth).

## 2. Lock the references and cameras for new designs (R002, R005, R011, R012)

- **No multi-view reference yet?** If you're starting from text, one photo or one view, first make a single concept sheet showing perspective, front, side, top and key details, generated **in one image from one prompt** so the views agree. Get it approved. It becomes the authoritative reference. If you can't generate images here, say so and ask the user to make the sheet with a tool that can, or render an orthographic greybox of front, side and top views for approval instead.
- **Audit the sheet for coherence before anyone approves it and before modeling (R012).** Follow `references/coherence-audit.md`: count levels, windows, doors, stairs and fixed features in every view; check that each exterior window lines up with something sensible inside; rule out perspective effects with a quick greybox; then list the conflicts and get decisions. Asking the image generator for consistency is not a check.
- Put the authoritative references in priority order. If they contradict each other (for example an exterior with 5 decks and a plan with 6), list the conflicts and get them resolved **before** building.
- Define **canonical comparison cameras** that match each reference view (position, target, field of view, orthographic or perspective) and get the user to confirm them. Every later comparison uses these exact cameras.
- **Every approval request lists its assumptions.** When you ask the user to approve a sheet or blockout, list what approving it locks in: rooms and features (including what's left out), levels, where stairs and doors are, overall size, budget, style and deliverables. Show the coherence-audit conflicts and how you propose to resolve each. Approving the look must not silently approve a missing bathroom or exterior stairs.
- Write the decisions to a project log (`PROJECT_LOG.md` or similar) as you go: references and priority, cameras, answers to the intake questions, budgets. Long threads lose early context; the log keeps it (R010).

## 3. Check capabilities individually

Do not infer one capability from another. Before relying on a step, check you can actually: view the reference images, generate concept images, run code, render and view screenshots, export and reimport a GLB, and run the target game or engine. Only claim checks that actually ran. If something is unavailable, hand over a script or ask for screenshots instead.

**Blender as a helper.** If Blender is installed, it may be run headless (`blender -b -P script.py`) for steps Three.js does poorly, mainly smoothing a body from a subdivision cage with creased character lines. Check it actually runs before relying on it. Export the result as GLB, load it back into the Three.js page, and verify it there; the user never needs Blender to view or edit the deliverable. Never make Blender a requirement: if it isn't available, do the same step in Three.js.

## 4. Build order

1. **Blockout gate for new shapes (R001).** Build plain masses only. Compare at the canonical cameras for silhouette and key proportions, side by side with the references. No trim, materials or detail on new shapes until this passes or the user accepts the difference. Preserve unchanged parts on focused edits.
2. **If walkable or rideable, lay out the interior now (R006):** avatar clearances, doors, aisles, stairs, lifts, seats, collision proxies, from the first layout, not retrofitted after the exterior is polished.
3. **Detail, materials, lighting** in the agreed style. For connected parts, derive both ends from shared attachment points and inspect the assembled joins. Compare each logo against the approved master (R016).
4. **For file delivery**, export and reimport after the last edit. Run the glTF validator for GLBs when available and recheck affected joins, materials and animation.
5. **For integration**, exercise normal runtime flows such as menus, placement and controls. For game assets, measure the first usable layout and repeat on the finished version using [runtime checks](references/runtime-checks.md).

## 5. Verify honestly (R005, R008, R013)

- **Wait for the scene to be fully drawn** before any screenshot or interaction test (see pitfalls). Confirm the loaded revision and frame are fresh. Expect the image to change only when the scene or view should visibly differ.
- **Use the right comparison.** Judge likeness against original art or photos at the agreed cameras. Earlier renders of the same asset can show regressions only. For edits, compare matched before/after views automatically where possible, then inspect the changed areas and neighboring parts. Follow [runtime checks](references/runtime-checks.md) for visual comparisons and performance tests (R015).
- **Measure the fit when matching photos or art (R013).** Fit a camera to each reference image from landmark points (wheel centres, corners, lamp edges), overlay the model's edges on the image, and report the reprojection error each pass so progress is a number, not an impression. Anchor scale on something of known size in the photos (a licence plate, a tyre, a door). Prefer near-orthographic photos for tracing profiles.
- **Look beyond the preset cameras before calling it ready.** Orbit to low, high and unscripted angles and look underneath and through openings. A raised shoulder and an empty shell were found by the user from angles the agent never checked.
- **Don't promise a fidelity percentage** ("99% match") unless a measurement method is agreed. Use a written checklist of silhouette, proportions, landmark features and colours, and report the differences that remain.
- Check clearances with **whole footprints and both ends** of stairs and ramps, from top, low, entrance and player views, not just centre points.

## 6. Done means each track is evidenced separately (R003)

Map requested deliverables to evidence. Separate measured results, untested items and the user's verdict. Omit unrelated tracks.

| Track | Evidence |
|---|---|
| Visual | Reference comparison or before/after diff, unexpected changes, remaining differences and acceptance status |
| Technical | Geometry and assembly checks, asset budgets, final export validation and reimport when requested |
| Runtime | Target app, controls, traversed routes and interactions, with any failures |
| Performance | Per device and route, compare baseline and candidate against targets for held views and motion separately. Label emulation and missing hardware checks. |
| Release | Merged, deployed, served revision checked (only if asked) |

Keep each verdict independent. Preserve agreed budgets and thresholds, report misses and record any approved changes separately (R009).
