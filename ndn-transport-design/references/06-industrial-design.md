# 6. Industrial design

The same hierarchy at product scale: robots, enclosures, tools, furniture hardware, scale models, micro-mobility. Purpose and architecture first, then volume, then graphics, then edges.

## Contents
- Ten questions (after Dieter Rams)
- Architecture: the product's package
- Volume and proportion
- Form semantics
- Part breakup
- Edge treatment: the chamfer and round hierarchy
- Designing for how it is made
- Robots and machines with a face
- Checks

## Ten questions (after Dieter Rams)

Rams' ten principles of good design (read the originals at vitsoe.com/about/good-design) turn into questions worth asking of any product:

1. What here is actually new, and does the form show it?
2. Does every decision make it more useful?
3. Is it something a person would want to look at for ten years?
4. Can someone understand what it does and how, without a manual?
5. Does it stay in the background until needed?
6. Does it promise only what it delivers?
7. Will it look dated when the current trend passes?
8. Is every detail resolved, including the ones underneath?
9. What does it cost in material and energy, and can it be repaired?
10. What can still be removed?

## Architecture: the product's package

List the components and constraints before shaping: PCB, battery, motors, display, sensors, connectors, cooling path, fasteners, hand and finger sizes, cable exits, centre of gravity, how it is opened for service. Arrange them into the smallest sensible volume, then choose which faces the user meets. A product drawn first and filled later gets thick walls, odd bulges and a late redesign.

## Volume and proportion

- Start from one **primary volume** (box, cylinder, wedge, disc). Add at most one secondary volume. Three competing volumes is a kit of parts, not a product.
- Use clear ratios between major dimensions — 1:1, 2:3, 1:2, the square root of two — rather than arbitrary ones. Near-miss ratios (1:1.1) look like errors.
- Give it a **stance**: a product also sits on something. A slight taper to the base, a shadow gap or feet set at the corners make it look placed rather than dropped.
- Decide the **front**. Orientation should be obvious from across a room.

## Form semantics

Form tells the user what to do:

- A recess invites a finger; a raised ridge says grip; a contrasting colour says "this moves".
- Round things rotate, long things slide, flat things press.
- Visual weight should match physical weight: the heavy end should look heavy.
- Group controls by function and make the most-used one the easiest to find by touch.

## Part breakup

Where the parts split is a design decision, not a tooling leftover.

- Put the split line **on an edge or feature**, never floating across a main face.
- Turn the gap into a **shadow line**: a small step or groove (0.3–0.5 mm for printed parts, similar for moulded) hides tolerance and looks intentional.
- Colour and material changes should happen at part breaks, so they are real.
- Fasteners: hide them (underside, under feet or labels) or celebrate them (aligned, same type, same orientation). Nothing in between.

## Edge treatment: the chamfer and round hierarchy

Raw edges make a model look like a CAD primitive. Every edge on a delivered design gets a deliberate treatment. Use three sizes only:

| Tier | Where | Typical size on a hand-sized product |
|---|---|---|
| Primary | The edges that define the silhouette | 3–8 mm round, or a 2–4 mm chamfer |
| Secondary | Edges of features: buttons, recesses, bosses | 1–2 mm |
| Break | Every remaining sharp edge, for touch and print quality | 0.3–0.6 mm |

Guidance:

- **Chamfer or round — choose per product.** Chamfers read precise, technical, machined; rounds read soft, friendly, moulded. Mixing is possible (rounds in plan, chamfers in section) but must be a rule, not an accident.
- **Scale with the part.** Keep the ratios between tiers; multiply all three for larger objects.
- A chamfer catches a single clean highlight line: use it where you want an edge to read from far away.
- Constant-radius fillets are G1 (see `04-surfacing.md`). On a hero edge, use a curvature-continuous blend if the tool has one.
- For FDM printing, bottom edges take chamfers better than rounds (no overhang at the first layers); 45° is self-supporting.

## Designing for how it is made

| Process | What it asks of the form |
|---|---|
| FDM 3D printing | Overhangs under 45°, flat base, wall thickness in multiples of nozzle width, chamfers on the bed face, split large parts on a feature line, clearances 0.2–0.4 mm for fits |
| Resin printing | Drain holes for hollows, supports on hidden faces, thin walls possible |
| Injection moulding | Draft 1–3°, uniform wall (often 1.5–3 mm), ribs about 60% of wall, no undercuts without slides, split line placement |
| Sheet metal | Bend radii, relief cuts, flat patterns; faceted language comes free |
| CNC machining | Internal corner radii equal to tool radius, reachable faces; chamfers come free |

Let the process show. A printed part with honest layer direction and designed seams looks better than one pretending to be moulded.

## Robots and machines with a face

For robots, companions and anything people will read as a character:

- **Proportion is personality.** Large head and eyes read young and friendly; long limbs and small head read capable and distant. Choose for the role.
- **Keep the face simple.** Two eyes and one expressive element are enough. A display for emotion should use few, large, slow shapes; avoid near-human realism.
- **One signal.** A single light or display tells state (listening, working, fault). Multiple lights become noise.
- **Show the joints.** Honest pivots and gaps look more trustworthy than a seamless shell that pinches.
- **Safety is form:** no pinch points, rounded contact surfaces, nothing at eye height that protrudes.
- The stance rules still apply: wide base, low visual mass, limbs at the corners.

NDN's humanoid face redesign and desktop mini robots follow this: one display band as the signal, printed shells with a visible chamfer hierarchy, ink and bone as the base colours.

## Checks

- Can you name the primary volume in one word?
- Does every split line sit on a feature?
- Are there exactly three edge sizes, and is no edge left raw?
- Can it be made by the intended process without supports, slides or hand finishing?
- What would Rams remove?
