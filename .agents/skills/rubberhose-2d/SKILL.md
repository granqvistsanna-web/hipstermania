---
name: rubberhose-2d
description: Build and test flexible 2D arms and legs for JavaScript and Canvas characters. Use for curved IK, elbow or knee direction, taper, adjustable stretch, pinned wrists, planted feet and prop contact in rubber hose animation.
---

# Rubberhose 2D

Use the bundled [engine](assets/rubberhose.js) as a classic browser script or require it from Node. Copy it with the character or inline it at build time for portable previews. The solver is independent of the renderer. The outline helper needs browser Path2D.

## Bind a limb

Measure rest length along the limb in character units. Keep all coordinates in one space, with positive y down. For a world pin, apply the inverse parent transform to the target on every frame. Drive the grip or shoe from the solved endpoint. When pinning a specific fingertip or shoe sole, choose the grip angle independently and subtract the rotated and scaled contact offset first.

```js
const arm = Rubberhose2D.solve({
  start: [40, 35], target: [145, 90], length: 155,
  bend: 1, roundness: .85, bias: .52, compression: .15, stretch: .12
})
ctx.fillStyle = '#7d2638'
ctx.fill(Rubberhose2D.outline(arm, 18, 12, Math.max(0, 1 - 12 / (arm.arc || 1))))
const wrist = arm.at(1) // point in local units, angle in radians from +x
```

- Set bend to +1 for clockwise or -1 for counterclockwise from the start-to-target axis. Pick a consistent pole per shot. For coincident anchors set axis to an explicit nonzero direction. Avoid moving a target straight through the root in free IK. Use a guide across that crossing.
- Set roundness from 0 (hinge) to 1 (smooth). Bias from .01 to .99 positions the bend along the chord. Compression from 0 to 1 lets the length shorten toward the straight-line distance. Stretch is extra reach as a fraction of length. Use limb.miss in local units to flag unreachable pins. The renderer must use limb.end, even when it differs from the request.
- To retain a projected elbow or knee from an authored performance, pass guide as [x,y]. It replaces the bend pole. The solver fits that joint when the length budget allows and pulls it inward otherwise. Keep guides independent of previous frames for seeking.
- Use limb.at(t) with normalized arc distance for seams, cuffs and hand orientation. limb.points follows the curve, limb.joint marks the bend and limb.arc measures the path. outline takes start and end radii and an optional normalized end distance. Its round cap extends beyond that distance by the end radius. Overlap a rigid cuff and preserve separate prop and hand layers.

## Check the result

Run `node scripts/check.cjs` from this skill directory. In the actual renderer compare identical frames with the old rig, then inspect full extension, deep folds, reversal, and a pinned contact while the parent moves. Measure world-space drift and missed reach separately. Check both draw orders, especially sleeves crossing a torso or fingers behind a phone.

In Hipstermania, the example adapter is `characters/studio/rubberhose/limbs.js`. Build from the project root with `node characters/studio/rubberhose/build.cjs`, then run `node characters/studio/rubberhose/check.cjs` with Playwright and Chromium available. The lab uses the character studio artwork and poses. Film shots have their own renderer.
