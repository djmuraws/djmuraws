# Batch 003 — asset and gameplay consolidation
Recovered original backlog groups: 1–15 vehicles/assets; 16–35 Bay City reconstruction; 36–50 economy; 51–65 culture/events; 66–85 open-source gameplay; 86–93 sound; 94–100 original content. Individual titles other than confirmed #20 and #85 remain unavailable; do not mark invented numbers complete.

## Actual starting point
Inspected saved Hells-First-Half-Mile.html: Canvas 2D, existing car rendering, car entry/exit, steering, photo framing and score, two rotating storefront jobs, cash in localStorage, touch and keyboard controls. Preserve these systems. Do not require Godot or a 3D migration for M0.
Existing source has prototype x/y coordinates, not geographic coordinates. Keep this distinction from the Sanborn import.

## Work performed
- 12 candidate repositories or asset packs recorded in open-source-assets.csv, grouped by original backlog ranges. CC0 and MIT statements are from provider listings or repository metadata; no third-party files copied.
- Prefer CC0 top-down sprites (VEH-001–004) for current build. Retain procedurally drawn coupe if they look anachronistic.
- 3D sources stay deferred; use them only if later prototype needs 3D.
- Added an original, dependency-free vehicle sprite kit with five period-inspired overhead silhouettes. These are not exact licensed-brand reproductions and not historical evidence.

## M0 acceptance before additional detail
1. Player can walk to car, enter, drive without getting stuck, exit.
2. Photograph target, keep/retake photo, return to press, receive pay.
3. Repeat for second job; maintain cash on reload.
4. Keyboard and touch controls work.
5. Maintain clear goals and keep offline operation.
## Next increment
Test vehicle sprites in current Canvas renderer, add two-way traffic along existing legal lanes, then a delivery job. Do not delay this on original 1966 photos or map precision. Review period-specific signage, traffic controls and vehicle proportions later.
## Asset import rules
Download only official free archives; record item and file path, original URL, SHA256, license and author. Inspect archive, avoid executable payloads, test sprite orientation and scale (current car ~98 x 44 game units), keep collision box stable. For MIT, retain license text and required copyright notices; for mixed-license repositories review every imported asset. No GTA assets, extracted commercial game files, or unlicensed period imagery. No fees.
