# 4. Surfacing

The muscles. Surfaces are judged by what light does on them, so surfacing is the design of reflections.

## Contents
- Sections first
- The anatomy of a body side
- Highlights and how to read them
- Feature lines
- Surface languages
- Continuity: G0 to G3
- Class-A in brief
- Surface and aerodynamics
- Faults and fixes

## Sections first

A surface is a family of sections. Before thinking about lines, decide the **Y-section** (cut across the car) at three stations: through the front wheel, the door, the rear wheel. Then the **X-section** (along the car) at the centreline and at the shoulder. If these five curves are good and change smoothly from one to the next, the surface between them will be good.

A section has an **acceleration**: where curvature tightens. A constant arc is dead; a curve that is nearly flat and then turns quickly has tension. Most car surfaces are "flat with tension" — large radii that accelerate into the edges.

## The anatomy of a body side

From top to bottom, a typical Y-section through the door:

1. **Roof and cant rail.**
2. **Greenhouse** leaning in (tumblehome).
3. **Belt / shoulder** — the break between glass and body; often the widest point and the main light-catcher.
4. **Upper body side** — usually positive (convex), facing up and out, catching sky.
5. **Feature or body-side line** — where the surface changes direction.
6. **Lower body side** — often turned down or made concave (negative) so it goes dark and lightens the mass.
7. **Rocker / sill** with tuck-under.

The alternation of light-catching and shadow-catching faces is what makes a body side read at distance. Three bands (light, dark, light) is a classic recipe; one clean band is purist; five is noise.

## Highlights and how to read them

On a glossy body the highlight is the reflection of the horizon and sky. Its path tells you the surface quality:

- A highlight that runs **smooth, even and unbroken** nose to tail: controlled surface.
- A highlight that **wobbles, pinches or jumps** at a panel boundary: curvature break.
- A highlight that **widens**: the surface is flattening. That **narrows**: it is tightening.
- A highlight that **dies** before reaching the end of a panel: the surface twists away from the light.

In CAD, read the same thing with zebra stripes, a reflection map or curvature combs. In clay studios it is done with reflective film and strip lights. In a rendering, look for the horizon line on the body side and follow it.

Design the highlight on purpose: decide where the main one starts, where it is strongest (often over the rear wheel) and where it resolves.

## Feature lines

A feature line is where two surfaces meet at a tighter radius. Rules that hold across eras:

- **Few.** One or two main lines per side. Each extra line halves the strength of the others.
- **Long.** A line should begin and end at something — a lamp, a wheel arch, a shut line — or fade out deliberately by its radius opening until it becomes surface.
- **Related.** Lines either run parallel, converge to a common point, or clearly oppose. Nearly-parallel lines look like mistakes.
- **Aimed.** Extend each line in your head: it should point at a wheel centre, a lamp or the ground contact, not at nothing.
- **Sharp is a radius choice.** A radius of a few millimetres reads as a crisp line on a pressed panel; one of 10 mm or more reads soft. Choose per line and keep the hierarchy.

## Surface languages

| Language | Recipe | Risk |
|---|---|---|
| Monolithic / pure volume | One full surface, minimal lines, form by section change only | Looks heavy or bland if the sections are weak |
| Taut and architectural | Near-flat planes, crisp long lines, tight radii | Looks cold or folded-paper if proportions are not excellent |
| Sculptural / muscular | Strong positive volumes over wheels, deep negative between | Overworked, restless |
| Faceted | Planar facets meeting at hard edges | Highlights jump; needs disciplined facet sizes |
| Soft-tech | Large radii everywhere, flush details | Soap-bar anonymity |

Pick one and apply it to every part, including the bumper, mirror and wheel. The NDN house language sits between monolithic and taut: calm primary surfaces, a small number of crisp edges, primary geometry visible.

## Continuity: G0 to G3

How two curves or surfaces join:

- **G0 — position.** They touch. There is a visible crease; reflections break.
- **G1 — tangent.** They share direction at the join. No crease, but a reflection kinks: fine for hidden or functional surfaces.
- **G2 — curvature.** They share radius at the join. Reflections flow across. The baseline for visible exterior surfaces.
- **G3 — rate of change of curvature.** Highlights flow with no visible change of speed. Used on the most exposed surfaces.

A plain constant-radius fillet between two flats is only G1 — its highlight has hard edges. This is why automotive transitions use curvature-continuous blends, and why a fillet tool default often looks cheap on a body.

## Class-A in brief

Class-A is the final production surface data for everything seen or touched. It is a craft discipline with company-specific standards, typically: G0–G2 within tight tolerances at every boundary, G3 where highlights are critical, simple low-degree patches with orderly control points, no unwanted inflections, and all engineering needs (flanges, gaps, draft, tool split lines) built in. It happens after design freeze. Concept modelling does not need Class-A; it needs surfaces good enough to judge.

## Surface and aerodynamics

Sculpture and airflow negotiate, especially on EVs. Useful facts when shaping:

- Air wants a smooth nose, attached flow along the sides, and a clean, sharp separation at the tail. A crisp trailing edge on the rear lamp or spoiler is functional.
- Wheels and arches are major drag sources: flush wheel faces, air curtains and tight arch gaps help.
- A tapering plan and a falling roof reduce the wake — and reduce rear headroom and boot. That trade is the designer's to argue.
- Deep surface negative that looks dramatic can trap or trip flow; check before committing.

## Faults and fixes

| Symptom | Cause | Fix |
|---|---|---|
| Restless, "busy" body side | Too many lines, each short | Delete all but the strongest; extend it |
| Looks like a blown-up balloon | Constant-curvature sections | Flatten the middle, accelerate into the edges |
| Dented look between wheels | Negative too deep or badly placed | Shallower negative; let highlight carry through |
| Lines that almost meet | Unresolved intersections | Make them meet at a point, or separate them clearly |
| Plastic-toy look in render | G1 fillets, uniform radii | Curvature-continuous blends; vary radius by hierarchy |
| Wheel arch looks stuck on | Arch lip not integrated with shoulder | Grow the arch out of the body section; shared highlight |
