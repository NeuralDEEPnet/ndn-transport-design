# 8. Briefs and prompts

A prompt is a brief written for a machine. Write the brief for a human first; the prompt then almost writes itself, and the views stay consistent because they share one description.

## Contents
- The design brief
- Design DNA
- Three divergent themes
- From brief to prompt
- The locked description block
- View set and camera
- Prompts for 3D generation
- What not to put in a prompt
- Worked example: Cyber JDM

## The design brief

```markdown
# [Project name] — design brief

**Purpose:** what it is for, in one sentence.
**User and context:** who, where, when it is used or seen.
**Archetype:** e.g. compact two-door coupé; last-mile cargo pod; desktop companion robot.
**Layout / package:** powertrain and position, seats, key components.
**Hard points:** wheelbase, wheel size, overall length/height/width, H-point, anything fixed.
**Target proportions (wheel units):** WB/D, L/D, H/D, D/H, overhangs — from `02-package-and-proportion.md`.
**Gesture:** wedge / rear-biased arc / horizontal / falling line.
**Surface language:** monolithic / taut / sculptural / faceted / soft-tech.
**Graphics:** DLO idea; front idea; rear idea; light signature.
**CMF:** body colour and finish, secondary finish, accent.
**Design DNA:** three principles, three anti-principles.
**Constraints:** process, cost, regulations, scale, print bed.
**Deliverables:** views, model format, scale.
**Assumptions:** everything guessed, listed so it can be corrected.
```

Fill every line. Where the person gave nothing, choose, and list the choice under assumptions.

## Design DNA

Three principles and three anti-principles, each able to reject an attractive option.

- Weak: "modern, dynamic, premium". Rejects nothing.
- Strong: "One unbroken shoulder line from lamp to lamp." "No surface without a job: no fake vents." "Wheels read first in every view."
- Anti-principles name the tempting wrong answer: "Not aggressive — no angry lamps." "Not retro — no round headlamps."

## Three divergent themes

When starting from scratch, propose three themes that differ in **core logic**, not colour:

- different layout or cabin position (cab-forward monovolume vs. long-bonnet coupé);
- different gesture;
- different surface language.

Describe each in three lines plus its key proportions. Let the person choose before developing.

## From brief to prompt

Image models respond to concrete, physical description in the order a designer thinks. Build the prompt in this order:

1. **Subject and archetype** — "compact two-door electric coupé concept".
2. **Proportion and stance** — "long wheelbase, very short overhangs, wheels at the corners, large 21-inch wheels filling the arches, low roof, cabin set rearward".
3. **Gesture and surface** — "single rising shoulder line, taut near-flat surfaces with crisp edges, clean body side with one feature line".
4. **Graphics** — "slim full-width front light bar, closed body-colour nose, blacked-out pillars, floating roof".
5. **CMF** — "satin deep-ink body, gloss black lower sill, one cyan light accent".
6. **View and camera** — "front three-quarter view, eye level 1.2 m, 85 mm lens".
7. **Light and setting** — "soft overcast studio light, long horizon reflection on the body side, plain light-grey cyclorama floor".
8. **Rendering intent** — "automotive design studio rendering, physically accurate reflections" or "marker and pencil design sketch on white paper".

Proportion words do more than style words. "Short front overhang, long dash-to-axle" changes the car; "dynamic, futuristic, sleek" does almost nothing.

## The locked description block

Write items 1–5 once and reuse them word for word in every view. Only the view, camera and light change. This is the single most effective way to get a consistent set from a model with no memory.

```
[LOCKED] Compact two-door electric coupé concept. Long wheelbase, very short
overhangs, wheels at the corners, large wheels filling the arches, low roof,
cabin set rearward. Single rising shoulder line, taut near-flat surfaces, crisp
edges. Slim full-width front light bar, closed body-colour nose, blacked-out
pillars. Satin deep-ink body, gloss black lower sill, one cyan light accent.
```

## View set and camera

| View | Camera | Use |
|---|---|---|
| Side elevation | Orthographic or 200 mm+ lens, axle height, perfectly side-on | Proportion. Always generate this first |
| Front 3/4 | 70–100 mm, 1.0–1.3 m high, about 30° off the nose | The hero view |
| Rear 3/4 | Same lens and height, about 30° off the tail | Rear graphic, shoulder |
| Front and rear elevation | Long lens, axle height | Stance, trapezoid |
| Top / plan | Orthographic, directly above | Plan taper |
| Detail | 100 mm, close | Lamp, wheel, shut lines |

- Long lenses (70 mm and up) show true proportion. Wide lenses flatter the nose and lie about overhangs; use them for drama only after the design is settled.
- Neutral studio light and a plain ground for design views. Save the neon street for the poster.
- Ask for "no motion blur, no people, no text, no logos".

## Prompts for 3D generation

Text-to-3D and image-to-3D tools need even plainer input:

- Give one clean image: side-on or 3/4, plain background, even light, no reflections of an environment, whole object in frame.
- Describe the object as solid geometry: "single closed body, four separate wheels, no interior".
- State the scale and purpose: "for FDM printing at 1:24, minimum wall 1.2 mm".
- Expect a blockout, not a finished surface. Use it for proportion and volume, then rebuild cleanly (see `09-3d-modelling.md`).

## What not to put in a prompt

- **Real brand or model names, or "in the style of" a named living designer.** Describe the qualities instead: "1970s folded-paper wedge" rather than a model name. Vehicle shapes and names are protected and licensed; outputs that reproduce them cannot be used.
- **Contradictions.** "Long bonnet, cab-forward", "minimal with aggressive vents".
- **Adjective stacks.** More than two mood words dilute the physical description.
- **Everything at once.** One archetype, one gesture, one surface language.

## Worked example: Cyber JDM

Cyber JDM is a Neural Deep Net studio concept direction. This example brief was written for this manual as an exercise in the method; it is a starting point, not a record of the original concept.

**Purpose:** a compact, driver-focused electric coupé in the NDN cyber language, taking the compact tuner-coupé archetype as its starting point.
**Archetype:** compact 2+2 coupé, rear-drive proportions.
**Target proportions:** WB/D 3.9, L/D 6.5, H/D 1.9, D/H 0.53, FOH/WB 0.30, ROH/WB 0.36.
**Gesture:** gentle wedge with a rear-biased arc over the back wheels.
**Surface language:** taut, near-flat planes, two crisp lines per side.
**Graphics:** slim horizontal lamps; closed nose; one full-width cyan light blade at the rear as the single signal; blacked-out A-pillar, body-colour C-pillar.
**CMF:** satin ink `#141417` body, gloss black lower, copper `#cf6628` brake and tow-hook accents, cyan signal.
**DNA:** (1) Wheels read first. (2) One signal per view. (3) Every vent is real. — Not retro pastiche. Not a body kit. Not neon.

```
[LOCKED] Compact 2+2 electric sports coupé concept, rear-drive proportions:
long dash-to-axle, short front overhang, cabin set rearward, large wheels
filling the arches, low roof. Gentle wedge with the shoulder peaking over the
rear wheel. Taut near-flat surfaces, two crisp feature lines per side,
functional intakes only. Slim horizontal headlamps, closed body-colour nose,
single full-width cyan light blade at the rear. Satin deep-ink body, gloss
black lower body, small copper accents.

[VIEW 1] Exact side elevation, orthographic, camera at axle height. Soft
overcast studio light, plain light-grey floor and wall. Automotive design
studio rendering. No text, no logos, no people.

[VIEW 2] Front three-quarter view, 85 mm lens, camera 1.2 m high, 30 degrees
off the nose. Same light and setting.

[VIEW 3] Rear three-quarter view, 85 mm lens, camera 1.2 m high. Same light
and setting; the cyan light blade is lit.
```
