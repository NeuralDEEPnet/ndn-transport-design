# 2. Package and proportion

The package is the arrangement of people, powertrain, wheels and structure. Proportion is what the package looks like from the side. Get these right and most of the design is done.

## Contents
- Package first
- Layouts and what they do to the side view
- The key dimensions
- Wheel units and archetype ranges
- Dash-to-axle
- Volumes: one-box, two-box, three-box
- Electric platforms
- Common proportion faults and the move that fixes each

## Package first

Before drawing a body, place:

1. **Occupants.** Seating reference point (H-point) height and position for each row. A low H-point (hips roughly 150–250 mm above the heels) gives a sports posture and a low roof; a high one (300–400 mm and more) gives command seating and an upright cabin.
2. **Wheels.** Diameter, wheelbase, track. Wheels are the unit of measure for everything else.
3. **Powertrain and energy.** Engine or motors, gearbox, fuel tank or battery, cooling.
4. **Hard points.** Fixed locations the body must clear or meet: wheel envelopes with suspension travel and steering lock, crash structure, windscreen base, roof over heads, bumper beam, ground line, legal lamp heights.

Draw this as a side-view diagram with boxes and circles before any styling. The `--svg` option of `scripts/proportion_check.py` produces one.

## Layouts and what they do to the side view

| Layout | Front overhang | Dash-to-axle | Cabin | Reads as |
|---|---|---|---|---|
| Front engine transverse, front drive | Longer (powertrain ahead of or over the axle) | Short | Forward | Efficient, compact |
| Front engine longitudinal, rear drive | Short | Long | Rearward | Premium, powerful |
| Mid engine | Longer nose relative to a short, cut-off tail | Very short; cabin pushed forward | Far forward | Exotic |
| Rear engine | Short front, mass over and behind the rear axle | Short | Mid | Distinctive, tail-heavy profile |
| Electric skateboard | Free; can be very short both ends | Free | Free; long wheelbase, wheels at corners | Depends entirely on the designer's choice |

Overhang follows driveline: front-drive cars need more front overhang to package the powertrain, rear-drive cars carry less in front and more behind. When a rendering shows a long bonnet with a long front overhang *and* a forward cabin, the layout is incoherent — say which layout the proportions imply and ask which is intended.

## The key dimensions

- **Wheelbase (WB)** — axle centre to axle centre.
- **Front and rear overhang (FOH, ROH)** — axle centre to the extreme of the body.
- **Overall length (L)** = FOH + WB + ROH.
- **Overall height (H)** and **ground clearance**.
- **Wheel diameter (D)** — outside diameter of the tyre, not the rim.
- **Dash-to-axle (DTA)** — front axle centre to the base of the windscreen / A-pillar foot, measured horizontally. Sources differ on the exact reference point; pick one and stay consistent.
- **Beltline height** — bottom edge of the side glass. **Body-to-glass ratio** — body side height against greenhouse height in side view.
- **Track** and **overall width**.

## Wheel units and archetype ranges

Designers measure a side view in wheels: set the tyre diameter to 1 and express everything else as a multiple. It makes any sketch checkable at a glance and independent of scale.

Rules of thumb for production-like vehicles (ratios, tyre diameter D = 1):

| Archetype | WB / D | L / D | H / D | D / H | FOH / WB | ROH / WB | DTA / D |
|---|---|---|---|---|---|---|---|
| City car | 3.7–4.2 | 5.8–6.6 | 2.4–2.8 | 0.36–0.42 | 0.25–0.34 | 0.20–0.30 | 0.45–0.80 |
| Compact hatch | 3.9–4.3 | 6.4–7.1 | 2.2–2.5 | 0.40–0.46 | 0.30–0.38 | 0.25–0.33 | 0.50–0.85 |
| Saloon / sedan | 4.0–4.5 | 6.8–7.5 | 2.0–2.3 | 0.43–0.50 | 0.28–0.36 | 0.33–0.42 | 0.60–1.10 |
| Sports coupé (front engine) | 3.6–4.15 | 6.2–7.0 | 1.8–2.1 | 0.47–0.56 | 0.26–0.36 | 0.32–0.42 | 0.85–1.35 |
| Mid-engine supercar | 3.6–4.0 | 6.2–6.8 | 1.55–1.8 | 0.56–0.65 | 0.36–0.44 | 0.26–0.36 | 0.25–0.65 |
| SUV / crossover | 3.6–4.1 | 6.0–6.7 | 2.1–2.5 | 0.40–0.47 | 0.28–0.36 | 0.30–0.40 | 0.55–1.05 |
| Pickup (double cab) | 3.9–4.5 | 6.6–7.4 | 2.2–2.5 | 0.40–0.46 | 0.26–0.32 | 0.36–0.46 | 0.55–1.00 |
| Van / MPV | 4.1–4.8 | 6.6–7.6 | 2.4–3.0 | 0.33–0.42 | 0.26–0.34 | 0.26–0.36 | 0.20–0.60 |

How to use the table:

- D is tyre outside diameter; FOH and ROH are front and rear overhang; DTA is dash-to-axle.
- It describes the **family**. A proposal well inside a row will look like that kind of vehicle; one outside will look like something else, or like a mistake.
- **D / H is the stance number.** The bigger the wheel against the body height, the more planted and athletic the read. Concept cars and scale models push it up deliberately.
- A simpler sketching guide that follows from it: roughly three wheels fit between the front and rear wheels of most cars, and a car is roughly two wheels tall (less for sports cars, more for utility vehicles).
- These are heuristics compiled from typical production dimensions for teaching. Verify against real benchmark vehicles in the target segment before committing a programme to them.

## Dash-to-axle

The distance between the front wheel and the base of the windscreen is the fastest read of what a car is. Long means a longitudinal engine behind the axle line and rear-drive proportions: the "prestige gap". Short means transverse front-drive or a cab-forward layout.

The question is never "is it long enough" but "is it right for this car". Stretching DTA on a front-drive package only moves weight and wastes cabin; faking it with a long bonnet and long front overhang reads as nose-heavy. Ways to improve the read honestly: move the front axle forward, pull the A-pillar base rearward, lower the cowl, or draw the A-pillar so its line aims at the front wheel centre.

## Volumes: one-box, two-box, three-box

- **One-box (monovolume):** bonnet, cabin and tail in one sweep. Vans, some EVs.
- **Two-box:** bonnet plus cabin-and-load. Hatchbacks, estates, SUVs.
- **Three-box:** bonnet, cabin, boot. Saloons, most coupés.

Fastbacks and coupé-SUVs blur the types. Decide which one the design is and make the silhouette say it in three or four lines. If the theme cannot be drawn in a handful of lines, it is not yet a theme.

**Visual weight** matters as much as length. A long rear overhang is balanced by more wheelbase or a visually lighter tail (taper in plan, rising lower edge). Check by asking where the mass sits relative to the wheels: over them is stable, beyond them is heavy.

## Electric platforms

A flat battery between the axles changes the constraints:

- Wheelbase can grow and overhangs shrink; wheels move to the corners.
- No engine means the cabin can move forward — but a very short nose with a tall body reads as a van. Many EVs keep some bonnet to hold a familiar proportion and crash length.
- The battery raises the floor by roughly 100–150 mm. To hide it: larger wheels, a dark lower body band (rocker graphic), a rising sill line, a longer wheelbase to stretch the body.
- Cooling openings shrink, so the front graphic needs a new organising idea (see `05-graphics-and-details.md`).
- Aerodynamics dominate range: smooth nose, tapering tail, flush details. These push every EV towards the same shape; identity has to come from proportion and graphics.

## Common proportion faults and the move that fixes each

| Symptom | Likely cause | Move |
|---|---|---|
| Looks nose-heavy | Front overhang too long for the wheelbase | Move front axle forward; shorten overhang; taper nose in plan |
| Looks like it is on tiptoe | Wheels too small for body height | Larger tyre diameter; lower body; tighter arch gap |
| Looks tall and narrow | Beltline too low or greenhouse too upright | Raise belt slightly; add tumblehome; widen track |
| Looks slab-sided and heavy | Too much body below the belt with no break | Add a shoulder; dark rocker graphic; lift the lower edge towards the rear |
| Sporty brief, family-car read | Cabin too far forward, DTA short, roof too high | Move cabin rearward; lower H-point and roof; longer bonnet line |
| Looks stubby | Wheelbase short relative to length; equal overhangs | Stretch wheelbase; make overhangs unequal |
| Generic "AI car" | Proportions averaged between archetypes | Choose one row of the table and commit to it |
