# 7. Critique

How to review a sketch, render, CAD model or photo the way a design director would: top down, specific, and ending in moves.

## Contents
- Before you start
- The five-level review
- Scoring
- Output template
- Reading an image
- Tone
- Worked example

## Before you start

1. **What is it meant to be?** Archetype, user, brief. A critique without a target is taste. If unknown, infer the most likely intent, state it, and review against that.
2. **What can you actually see?** List the views provided. A single front 3/4 hides side proportion and plan shape; say what you cannot judge and ask for a side view if proportion is the issue.
3. **What stage is it?** An ideation sketch is judged on theme and proportion only. A final model is judged on everything.

## The five-level review

Work down. At each level give: what works, what does not, one move. If a level is badly broken, say so and keep the levels below short — they will change anyway.

**0. Purpose and package**
- Does it look like what it is meant to be?
- Is the layout believable: room for people, powertrain, wheel travel, crash length?
- Product: is there room for the components; can it be opened and made?

**1. Bones — proportion and stance** (`02`, `03`)
- Wheelbase, overhangs and their balance; cabin position; dash-to-axle against layout.
- Wheel size against body height; arch gap; wheels at the corners.
- Body-to-glass ratio; tumblehome; plan taper.
- One gesture readable in the silhouette.
- Use wheel units. Run `scripts/proportion_check.py` when dimensions are known.

**2. Muscles — surfacing** (`04`)
- Section quality: tension or balloon?
- Highlight: continuous, designed, resolved?
- Number, length and relationship of feature lines.
- One surface language across all parts.

**3. Graphics** (`05`)
- DLO shape and its fit to the gesture.
- Front and rear: one idea, width, low weight, expression matching the product.
- Shut lines routed on features.
- Wheels matching the body.

**4. Details and CMF** (`05`, `06`)
- Does each detail have a reason?
- Edge hierarchy; nothing raw.
- Colour and finish serving the form.

## Scoring

Optional, useful for comparing iterations. Score each level 1–5:

| Score | Meaning |
|---|---|
| 5 | Studio quality; nothing to change |
| 4 | Sound; refinement only |
| 3 | Works, with one clear fault |
| 2 | Fault that undermines the level |
| 1 | Needs to be redone |

Weight the total towards the top: package ×3, bones ×3, muscles ×2, graphics ×1.5, details ×0.5 (maximum 50). A design scoring 5 on details and 2 on bones is a weak design with nice details, and the number should say so.

## Output template

```markdown
## Verdict
One sentence: what it is, the biggest strength, the biggest problem.

**Reviewed as:** [archetype / brief]  **Views seen:** [list]  **Cannot judge:** [list]

## 0. Purpose & package — n/5
Works: …
Problem: …
Move: …

## 1. Bones — n/5
(wheel-unit estimates or measured ratios here)
Works: …  Problem: …  Move: …

## 2. Muscles — n/5
## 3. Graphics — n/5
## 4. Details & CMF — n/5

## Top three changes
1. [highest level first] — the move, with a number or direction
2. …
3. …

**Weighted score:** nn / 50
**Next step:** what to produce next (e.g. a package-correct side view)
```

Keep it to one screen for a quick review. Expand a level only where the problem is.

## Reading an image

- **Find the wheels first.** Estimate tyre diameter, then count wheels between axles, wheels of height, overhangs as fractions of a wheel.
- **Find the ground line and horizon.** Perspective exaggeration (wide lens, low camera) makes any car look better. Mentally correct for it; note when the stance is the camera's doing.
- **Trace the main highlight** along the body side.
- **Squint** to see the graphic: three or four dark shapes on a light body.
- **Check consistency between views** on generated images: wheel count, lamp shape, door count and proportions often change from view to view. Call this out; it means there is no design yet, only pictures.
- **Generated-image artefacts:** melted wheel spokes, asymmetric lamps, shut lines that go nowhere, mirrors missing, impossible glass. List the ones that would mislead a modeller.

## Tone

- Lead with what is working; designers repeat what is praised.
- Be direct about the highest-level problem. Softening it wastes their next iteration.
- Give moves with direction and rough magnitude: "raise the belt 30–40 mm at the C-pillar", "drop one of the two body-side lines".
- Separate fact (overhang is 1.4 wheels) from judgement (that reads nose-heavy for a rear-drive coupé).
- Never rewrite the design into your own taste. Improve it towards *its* intent.

## Worked example

> **Verdict:** A mid-engine supercar theme with a convincing wedge gesture, held back by wheels too small for the body and a front overhang that makes it read front-engined.
>
> **Reviewed as:** mid-engine two-seat supercar. **Views seen:** front 3/4. **Cannot judge:** plan taper, rear graphic.
>
> **1. Bones — 2/5.** Estimated wheelbase 3.9 wheels and height 1.9 wheels: the height sits in sports-coupé territory, above the 1.55–1.8 family for this type. Front overhang about 1.5 wheels. *Move:* lower the roof by about 0.15 wheel or raise tyre diameter 6–8%; pull the nose in by a quarter of a wheel and taper it in plan.
>
> **Top three:** (1) wheel-to-body ratio, (2) front overhang, (3) remove the second body-side line so the shoulder highlight runs uninterrupted into the intake.
