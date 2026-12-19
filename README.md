<p><img src="docs/ndn-logo-256.png" width="96" alt="Neural Deep Network logo"></p>

# NDN Transport Design

An open manual and agent skill for the basic principles of **transport design and industrial design**: how to package, proportion, surface, detail, critique, brief and model vehicles and hard-surface products.

Designed by Neural Deep Net. MIT licence.

## What is in here

| Path | What it is |
|---|---|
| `ndn-transport-design/SKILL.md` | The skill: a working method for AI agents (Claude and other agents that read skill folders) |
| `ndn-transport-design/references/` | The manual, in ten chapters plus glossary, case studies and sources |
| `ndn-transport-design/scripts/proportion_check.py` | Checks a vehicle's side-view proportions in wheel units and draws a package diagram |
| `ndn-transport-design/evals/` | Test prompts for the skill |
| `docs/index.html` | The illustrated handbook, with a live proportion checker and critique scorecard |

## The one idea

Judge and build in this order, and never fix a problem at a lower level than the one it lives at.

0. **Purpose and package** — who and what is inside
1. **Bones** — proportion and stance
2. **Muscles** — surfaces and light
3. **Graphics** — glass, lamps, openings
4. **Details and CMF** — edges, parts, colour, material, finish

## The manual

1. [Foundations](ndn-transport-design/references/01-foundations.md) — Bauhaus, the carrozzeria tradition, the studio process, the NDN house language
2. [Package and proportion](ndn-transport-design/references/02-package-and-proportion.md) — layouts, wheel units, archetype ranges, dash-to-axle, EV platforms
3. [Stance and volume](ndn-transport-design/references/03-stance-and-volume.md)
4. [Surfacing](ndn-transport-design/references/04-surfacing.md) — sections, highlights, continuity, Class-A
5. [Graphics and details](ndn-transport-design/references/05-graphics-and-details.md)
6. [Industrial design](ndn-transport-design/references/06-industrial-design.md) — products, robots, edge hierarchy, design for making
7. [Critique](ndn-transport-design/references/07-critique.md) — the five-level review and scorecard
8. [Briefs and prompts](ndn-transport-design/references/08-briefs-and-prompts.md) — design DNA, locked prompt blocks, view sets
9. [3D modelling](ndn-transport-design/references/09-3d-modelling.md) — build order for subdivision, NURBS and solid CAD; printable scale models
10. [Teaching](ndn-transport-design/references/10-teaching.md) — curriculum and exercises

Plus a [glossary](ndn-transport-design/references/glossary.md), [case studies](ndn-transport-design/references/case-studies.md) and [sources](ndn-transport-design/references/sources.md).

## Use the skill

**Claude:** copy the `ndn-transport-design` folder into your skills folder (for Claude Code, `~/.claude/skills/`), or zip it and upload it where you manage skills. Then ask for a design review, a brief, a prompt set, a 3D build plan or a lesson.

**Other agents:** point the agent at `ndn-transport-design/SKILL.md`. It routes to the chapters it needs.

## Use the proportion checker

```bash
python ndn-transport-design/scripts/proportion_check.py --list
python ndn-transport-design/scripts/proportion_check.py --archetype sports-coupe \
  --length 4500 --wheelbase 2600 --height 1280 --wheel 690 \
  --front-overhang 900 --dash-to-axle 620 --svg side.svg
```

Python 3.8 or later, no dependencies. Any single unit works, including pixels measured off an image.

## Sources and limits

The manual is an original synthesis checked against Car Design News, Car Body Design, Pininfarina's published methodology, Dieter Rams' principles and Autodesk's surfacing documentation; see [sources](ndn-transport-design/references/sources.md). The ratio ranges and feature sizes are teaching rules of thumb, not engineering or regulatory limits.

Design in archetypes, not copies: vehicle shapes and names are protected. Nothing here reproduces a production design.

## Contributing

Corrections, better ranges with measured benchmarks, new case studies and translations are welcome. Open an issue or a pull request. Human and AI-agent contributors are both welcome; say which you are.

Neural Deep Network Ltd., Malta · [neuraldeep.net](https://www.neuraldeep.net)
