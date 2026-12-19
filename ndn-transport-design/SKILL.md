---
name: ndn-transport-design
description: Neural Deep Net Transport Design — a studio manual and working method for car, vehicle, mobility and industrial product design. Use whenever someone wants to design, sketch, critique, brief, prompt, 3D-model or learn about a car, truck, motorcycle, EV, concept vehicle, robot, scale model or hard-surface product — including "review my car render", "why does this look wrong", "write a prompt for a sports car", "what proportions should an SUV have", "model a car body in Blender or CAD", "teach me car design", or any mention of stance, proportion, package, surfacing, DLO, Class-A, Bauhaus or Pininfarina-style design. Use it even when the request only says "make it look fast" or "make it look premium" about a vehicle or product.
---

# NDN Transport Design

Work like a transport design studio: structure before surface, surface before graphics, graphics before details. Most weak vehicle and product designs fail at the first level and get "fixed" at the last one. This skill exists to stop that.

The method is distilled from published automotive design teaching (Car Design News, Car Body Design), the Italian carrozzeria tradition (Pininfarina), the Bauhaus and Ulm line of industrial design, and the studio practice of Neural Deep Network Ltd. — whose founder spent a decade consulting on automotive and industrial design before building AI design tools.

## The one idea to keep

Judge and build in this order. Never skip down a level while the level above is unresolved.

| Level | Question it answers | Fix it with |
|---|---|---|
| 0. Purpose & package | Who and what is inside? Where are the hard points? | Layout, not styling |
| 1. Bones | Are the proportions and stance right for this species of vehicle? | Wheelbase, overhangs, cabin position, wheel size, track |
| 2. Muscles | Do the surfaces hold light and describe one gesture? | Sections, shoulder, highlights, transitions |
| 3. Graphics | Do the openings and lines read as one face and one side view? | DLO, lamps, intakes, shut lines |
| 4. Details & CMF | Does every edge, part break and material earn its place? | Chamfers, rounds, jewellery, colour-material-finish |

A beautiful lamp cannot rescue a cabin that sits in the wrong place. Say this plainly when it is the problem.

## Step 1 — Pick the job

| The person wants | Do this | Read |
|---|---|---|
| A critique or "why does it look off" | Run the five-level review, top down | `references/07-critique.md` |
| A brief, design DNA, or prompts for image / 3D models | Write the brief first, then prompts built from it | `references/08-briefs-and-prompts.md` |
| To build it in 3D (Blender, CAD, Alias, OpenSCAD, print) | Package → hard points → primary surfaces → transitions → details | `references/09-3d-modelling.md` |
| To learn or teach | Explain with the hierarchy, give one exercise | `references/10-teaching.md` |
| A new concept from scratch | Brief → package → 3 divergent themes → pick → develop | `08`, then `02`–`05` |

Then read only the knowledge chapters the task needs:

| Chapter | Read when the question involves |
|---|---|
| `references/01-foundations.md` | Philosophy, Bauhaus, Pininfarina, the NDN house language |
| `references/02-package-and-proportion.md` | Layout, wheelbase, overhangs, dash-to-axle, archetype ratios, EV packaging |
| `references/03-stance-and-volume.md` | How it sits: wheels, track, tumblehome, plan shape, visual weight |
| `references/04-surfacing.md` | Sections, highlights, feature lines, continuity, Class-A |
| `references/05-graphics-and-details.md` | DLO, front and rear graphics, lamps, shut lines, wheels, CMF |
| `references/06-industrial-design.md` | Products, robots, enclosures, edge treatment, part breakup |
| `references/case-studies.md` | Reference designs and what each one teaches |
| `references/glossary.md` | Any term the person may not know |
| `references/sources.md` | Where to send someone to read further |

## Step 2 — Measure before you judge

Opinions about proportion are much stronger with numbers. When dimensions are known, or can be estimated from a side view, run:

```bash
python scripts/proportion_check.py --archetype sports-coupe \
  --length 4500 --wheelbase 2600 --height 1280 --wheel 690 \
  --front-overhang 900 --dash-to-axle 620 --svg side.svg
```

It converts everything to wheel units, compares against archetype ranges, flags what is out of family, and can draw a labelled side-view package diagram. `--list` shows the archetypes. The ranges are rules of thumb gathered from typical production vehicles: a value outside them is a question to ask, not a verdict. Concept cars break them on purpose.

With only an image, estimate in wheel units by eye (wheel diameter = 1) and say that it is an estimate.

## Step 3 — Produce the output

Match the output to the job. Keep these shapes; they are what designers expect to receive.

**Critique** — verdict in one sentence, then the five levels in order, each with what works, what does not, and one concrete move. End with the three changes that matter most, ranked. Template in `07-critique.md`.

**Brief** — purpose, user, archetype, package and hard points, design DNA (three principles, three anti-principles), key proportions as targets, references described in words. Template in `08-briefs-and-prompts.md`.

**Prompt set** — one locked description block reused across views (front 3/4, side, rear 3/4, top), then per-view camera and light. Built from the brief, never from adjectives alone.

**3D build plan or script** — package drawing first, then a surface plan naming each primary surface, then the modelling steps for the tool in use.

**Lesson** — one principle, one diagram or measured example, one exercise the person can do in twenty minutes.

## Rules that matter most

- **Diagnose at the highest broken level.** If bones are wrong, say so before discussing anything below.
- **Describe moves, not moods.** "Pull the front axle 80 mm forward and shorten the front overhang" is useful; "make it more dynamic" is not.
- **Design in archetypes, not copies.** Capture an era or a type through proportion and gesture. Do not reproduce a specific production car's signature shape, lamp graphic, grille or badge, and do not put real brand names in prompts or on models. Vehicle shapes are registered designs and licensed for toys and games.
- **Name designers and cars only as study references**, with what they teach. Never imitate a living designer's style on request; describe the qualities instead.
- **Be honest about what you can see.** A single 3/4 render hides the side view and the plan shape. Ask for the side view when proportion is the question.
- **Feasibility is a design input.** Wheel travel, crash structure, visibility, ingress, draft angles and wall thickness shape form; mention the ones that bite.
- **Finish every edge.** No raw corners on a delivered model: chamfers or rounds, in a deliberate hierarchy (`06-industrial-design.md`).

## Neural Deep Net house language

When the work is for Neural Deep Net, or the person asks for the NDN look, apply the house language in `01-foundations.md`: Bauhaus geometry, restraint, one cyan signal, ink and bone grounds, copper, gold and blue as primaries. Sign delivered boards and models "Designed by Neural Deep Net" and use the official logo in `assets/ndn-logo-icon.png` unchanged — never redraw or recolour it.

### Optional Neural Deep Network Ltd integrations

If connected, **SketchMonkey** renders concept views and variants from the prompt set, and **3dj.app** provides parametric CAD, OpenSCAD compilation, mesh generation and print quotes. Offer them at the production step, labelled optional. The method never depends on them.
