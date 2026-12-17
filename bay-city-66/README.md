# Hell’s First Half Mile

**Bay City, Michigan · 1966 · Midland Street**  
[Play the private build](https://hells-first-half-mile.djmurawski.chatgpt.site) · [100 research jobs](backlog.csv) · [Source catalog](research/sources.csv) · [Asset candidates](research/open-source-assets.csv)

## Where to start

Drive the block, try Midland Sprint twice to see the ghost, then spend earnings through Paper route. The next development task is to connect the three shop locations to the [building register](research/midland-buildings.csv) through stable IDs. Keep the current scene positions until period footprints are verified.

This folder holds research, prototype art and planning. The deployed game source is managed separately in Sites. The latest build covered here is Update 4, source revision `c8ef42bd192bac1a0800b34b6e383995b006da01` in that separate repository. The [batch 003 notes](research/batch-003.md) describe the earlier 2D file. The full backlog has since been recovered.

## What shipped

| Step | Player experience | Check before changing it |
| --- | --- | --- |
| 1 · Photo run | Walk, drive, frame a storefront and return for pay. Available through Help → Original photo run. | Reject a bad shot, pay $5 or $7 exactly once and preserve earnings after reload. |
| 2 · 3D block | First-person walking, third-person driving, pedestrian and vehicle traffic, 24 storefronts and three interiors. | Enter and exit the coupe. Collect one token per shop and check that all three persist. |
| 3 · Paper route | Three auto-driven routes with 6, 8 and 11 drops. Brake, throw left or right, chain deliveries and buy a wider hit zone or paint. | Check early, late and wrong-side throws. Quit without a payout. Verify purchases after reload. |
| 4 · Midland Sprint | Steer through six gates. Each miss adds two seconds. A clean finish earns $12. Race the saved best run. | Compare a straight pass and clean pass. Check the ghost, restart, quit and shared paper-route wallet. |

The photo game has its own cash balance. The two 3D activities share a wallet. Progress is local to the browser. Scripted checks covered core game flows. Real-device and new-player testing remain open.

## Build in this order

- [x] **M0 · Prove the loop.** Preserve walking, driving, photography, payment and retry. The browser build uses Three.js. Job 85 records the original Godot investigation. No Godot integration is claimed.
- [ ] **M1 · Make one block recognizable.** Use jobs 20, 17, 19 and 1. Start with the three addresses below, one car and dated street photos. Compare a screenshot with the source view. A tester should identify the target without a marker.
- [ ] **M2 · Give players reasons to return.** Keep the existing sprint and delivery jobs. Add engine audio that follows speed, pedestrians who stop at shop doors, then a second vehicle with different handling. Test one change at a time. Follow with weather that changes braking distance. See jobs 86, 67, 66 and 75.
- [ ] **M3 · Open the river crossing.** Verify the Third Street swing bridge, river traffic and street network. Build a route where waiting or detouring changes the delivery outcome. See jobs 29, 65, 21 and 22.
- [ ] **M4 · Connect the economy.** Simulate one employer, shift traffic and a diner. A shift change should alter arrivals and sales in a reproducible test. See jobs 46, 48, 72 and 100.

These are milestones, separate from update numbers. The CSV preserves the original research queue. Its status fields describe planning at intake. Batch targets are maximums, not release requirements. No recurring schedule is enabled by this document.

## First implementation ticket • Shop identity

| Key | Address | Roofline proxy | Existing prototype |
| --- | --- | ---: | --- |
| MID-501-505 | 501–505 E Midland | 28 ft | Hardware |
| MID-506 | 506 E Midland | 32 ft | Guntermann |
| MID-507 | 507 E Midland | 38 ft | Palace |

1. Read the register and join by key. Keep scene position, historical coordinates, building name and tenant in separate fields. Retain a fallback when width, depth or tenant is unknown.
2. Map the old token indexes 0, 1 and 2 to MID-501-505, MID-507 and MID-506 respectively. Preserve existing collections when the store order changes.
3. Resolve delivery destinations by stable key before changing the shop order. Recheck all 25 drops in both travel directions across the three routes.
4. Replace one facade at a time. Cite source, sheet or page, date, rights and confidence. The heights are later measurements. The displayed businesses and interiors are illustrative.
5. Finish when a reordered fixture preserves tokens, all destination names and wallet balances. Compare screenshots on desktop and a phone.

## Research and reuse

- [Sanborn import](research/sanborn/README.md) covers 36 dated traces of 22 features, mostly east bank. Its ten modern Midland reference points do not establish 1966 footprints for the 500 block. Keep them in a separate layer.
- [Acquisition notes](research/acquire.md) describe map retrieval. Record unsuccessful searches and avoid duplicating sources. Mark each historical claim documented, reconstructed, inferred or fictional.
- The live game uses MIT-licensed Three.js and its OBB collision helper. The route rules, ghost playback and procedural vehicles are project code. The [overhead vehicle sheet](assets/prototype/vehicles.svg) is separate prototype artwork.
- Before importing a candidate, record the upstream revision, license, attribution, asset exceptions, supported platform and test result. Confirm redistribution rights separately for models, textures, audio and photos.

## Release checklist

- [ ] Run `node smoke.cjs` and `node test3d.mjs` in the game source checkout. Record failures and the tested revision.
- [ ] Try touch and keyboard controls, a fresh save, an existing save, reset, quit and reload.
- [ ] Ask three new players to try the photo run. Aim for two unaided finishes within five minutes and one voluntary replay. Record where players hesitate.
- [ ] Update the milestone notes, research evidence and release record. Keep the previous playable mode accessible.
