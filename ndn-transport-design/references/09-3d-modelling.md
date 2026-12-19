# 9. 3D modelling

Building a vehicle or product in 3D in the same order it is designed: package, bones, primary surfaces, transitions, details, finish.

## Contents
- Choose the tool for the job
- The build order
- Step 1: package and hard points
- Step 2: the curve network
- Step 3: primary surfaces
- Step 4: transitions
- Step 5: graphics, cut lines and parts
- Step 6: details and edge finishing
- Subdivision modelling notes (Blender)
- Solid CAD notes (OpenSCAD, CadQuery, FreeCAD, 3dj.app)
- Scale models and printable vehicles
- Checks before delivery

## Choose the tool for the job

| Tool family | Strength | Use for |
|---|---|---|
| Subdivision / polygon (Blender, Maya) | Fast, sculptural, good for visuals | Concept volumes, renders, animation |
| NURBS surfacing (Alias, Rhino) | Curvature control, Class-A | Design development, production surfaces |
| Solid B-rep CAD (FreeCAD, Fusion, OpenCascade, CadQuery) | Exact dimensions, STEP, parametric edits | Engineering parts, enclosures, print sources |
| Code CAD (OpenSCAD, CadQuery scripts) | Repeatable, parametric, agent-friendly | Families of parts, configurators, scale toys |
| Sculpting (ZBrush) | Organic detail | Clay-style exploration |

A comparison run in the NDN studio — the same monster-truck design built in Blender and in FreeCAD — gave identical printed results (volumes and print times matched to within a gram and a minute). The practical split that came out of it: keep the CAD or script as the source of truth for manufacture, and use the polygon tool for visuals and fast iteration.

## The build order

1. Package and hard points
2. Curve network (the bones)
3. Primary surfaces (the muscles)
4. Transitions
5. Graphics, cut lines, part breaks
6. Details and edge finishing

Do not start step 3 until the side view of step 2 passes the proportion check. Do not fillet anything before step 4. Detailing an unresolved volume is the most common wasted effort in 3D.

## Step 1: package and hard points

- Set units and scale. Origin at the front axle centre on the ground plane, X rearward, Z up is a common automotive convention; any consistent convention works.
- Place wheels as cylinders at true diameter, width, wheelbase and track.
- Add blocks or mannequins for occupants, battery or engine, and any fixed components.
- Draw the ground line, the roof clearance over heads, bumper extremes.
- Lock this layer. The body is built around it.

## Step 2: the curve network

Four families of curves define a car body:

- **Side-view silhouette** on the centreline (Y0): bonnet, screen, roof, deck, bumpers.
- **Plan-view outline** at the widest section: nose taper, waist, tail taper.
- **Key lines in 3D:** shoulder, beltline, rocker, wheel-arch openings.
- **Sections** at front axle, B-pillar and rear axle.

Use as few control points as possible; a good car curve is often a single span with four to six points. Check each with a curvature comb: it should rise and fall smoothly without wiggles or sign changes you did not intend.

## Step 3: primary surfaces

Build the big faces first and build them **larger than needed**, overlapping, each as a simple surface: body side, bonnet, roof, screen, rear, wing tops. Let them intersect. Do not model around the lamps or doors yet.

Check with zebra stripes or a studio reflection map. If the highlight on a primary surface is poor, no transition will rescue it.

## Step 4: transitions

Now join primaries with blends: shoulder, wing-to-bonnet, roof-to-side.

- Use curvature-continuous (G2) blends on visible joins.
- Vary the blend radius along its length where the design needs it: tight at the front, opening towards the rear makes a line "fade out".
- Corners where three blends meet (the "ball corners") are the hardest part of surfacing. Build them last and keep them small.

## Step 5: graphics, cut lines and parts

- Project the DLO, lamp outlines and openings onto the finished surfaces and trim.
- Add shut lines as small grooves; typical exterior gaps are 3–5 mm at full scale. At model scale, exaggerate (see below).
- Split into parts where real parts split.
- Give glass, lamps and wheels their own objects and materials.

## Step 6: details and edge finishing

- Apply the edge hierarchy from `06-industrial-design.md`: primary, secondary and break edges, three sizes only.
- Add return flanges to panel edges so nothing looks paper-thin.
- Wheels, tyres with a sidewall profile, brake discs, lamp internals, mirrors, handles, wipers if the stage calls for them.
- Branding: for Neural Deep Net work, deboss "Designed by Neural Deep Net" on the underside or baseplate (0.4–0.6 mm deep, text height at least 3 mm for FDM) and use the official logo file as supplied, never a redrawn one.

## Subdivision modelling notes (Blender)

- Work with a mirror modifier on the centreline and a subdivision modifier at level 2.
- Keep the cage **all quads**, with evenly spaced edge loops following the flow of the form: loops around wheel arches, loops along the shoulder.
- Start from the side silhouette as a plane, extrude across to the plan outline, then pull sections.
- Control sharpness with **supporting loops or bevels**, not edge creasing alone; a bevel with two or three segments gives a real radius and a clean highlight.
- Cut panels late, with a solidify modifier for thickness and a small bevel on each panel edge to make shut lines catch light.
- Avoid poles (vertices with three or five edges) on large flat areas; hide them in corners or under features.
- Check with a matcap or a striped HDRI, not flat shading.

## Solid CAD notes (OpenSCAD, CadQuery, FreeCAD, 3dj.app)

Solids are well suited to products, chassis, wheels and stylised or scale vehicles.

- Build the body as a **loft through cross-sections** along the length, or as the intersection of an extruded side profile and an extruded plan profile. The intersection method gives a recognisable car from two drawings and is easy to parameterise.
- Parameterise by the proportion variables: `wheel_d`, `wheelbase`, `front_oh`, `rear_oh`, `height`, `track`, `belt_z`. Then the proportion table in `02` becomes a set of presets.
- Subtract wheel arches as cylinders slightly larger than the tyre; add arch flares as thin rings.
- Chamfer and fillet last, largest radius first. If a fillet fails, the underlying geometry usually has a tiny face or a near-tangent edge: fix that rather than shrinking the fillet.
- Booleans on meshes need watertight inputs; validate (no non-manifold edges) before export.
- Export STEP for engineering, STL or 3MF for print.

## Scale models and printable vehicles

- **Exaggerate for scale** (see `03-stance-and-volume.md`): larger wheels, wider track, simpler features.
- **Minimum feature sizes for FDM:** walls 1.2 mm or more, embossed or debossed detail 0.4–0.8 mm, panel-line grooves 0.4–0.6 mm wide, text 3 mm high or more.
- **No supports by design:** split body and chassis at the sill line, flat base down, overhangs under 45°, bridge short spans, chamfer the bed-side edges.
- **Rolling wheels:** separate wheel and axle, 0.3–0.4 mm radial clearance, or print-in-place with a 0.3 mm gap; a metal rod axle outlasts a printed one.
- **Snap fits and pegs:** 0.2 mm clearance for a push fit; print a small fit-test piece before the full body.
- **Paint and colour:** recess areas meant for a second colour by about 0.6–0.8 mm so they can be filled or painted cleanly, or plan a filament change at a layer height that coincides with a colour break.

## Checks before delivery

- Side view passes the proportion check against the brief.
- Zebra or reflection check on every primary surface.
- No raw edges; three edge sizes only.
- Watertight, manifold, correct normals, real-world scale and units stated.
- Parts named; origin and orientation sensible; print orientation noted.
- Render from the standard view set (`08-briefs-and-prompts.md`) on a neutral ground with a long lens.
