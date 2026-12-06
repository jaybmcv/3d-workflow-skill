# R015 Compare stationary views and movement separately

- **Status** — hypothesis
- **Applies when** — assessing an interactive asset or optimizing a rendered scene.
- **Action** — compare the same views, routes and interactions on each target profile. Separate frame timing from scene counts. Pair automatic image differences with inspection.
- **Evidence** — in a multi-room scene survey, held views stayed within the draw budget while rapid turns briefly exceeded it. In paired renders the overall image differences were small. A separate viewer case in the Three.js pitfalls showed hardware costs that software rendering obscured. These observations motivate the checks, without establishing universal thresholds or a measured benefit on phones.
- **Exceptions** — a still illustration needs only the relevant visual checks. Where hardware or baselines are absent, limit claims to the observations available.
- **Verify by** — exercise a boundary in both directions. Record per-route frame intervals and draw peaks, inspect matched images for lost detail, and exercise the affected controls. A stationary improvement must not conceal a regression in motion.
