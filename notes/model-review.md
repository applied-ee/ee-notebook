# Model-Led Technical Review

A first pass over the whole notebook to find technical errors. It feeds the [Content Vetting Plan](../content/docs/vetting-plan.md) and does not replace it. This is a working document, not part of the published site.

## Why

Most of the notebook was written with an older, less capable model, and no page has been reviewed. Four errors about power amplifiers were found by chance while *Audio Power Amplifiers* was being written, and fixed on 2026-12-28. Nobody has looked for others systematically.

Size on that date: about 515 content files and 650,000 words. Before those fixes, a search found no page that linked to an external source.

## What This Pass Can and Cannot Do

It can check arithmetic, formulas, units, logic, and consistency between pages, and compare claims with sources that can be read online.

It cannot do bench work, read a book that is not available, or approve safety content. So:

- **It never sets a page to `reviewed`.** A checked page becomes `in-progress`, with `source-checked` or `calculated` in `method`, a note, and the date.
- **The vetting plan's safety rule stands.** Every safety page still needs a working engineer's approval. This pass only prepares it.
- **"I remember it differently" is not evidence.** A newer model can also be confidently wrong.

## Method

For each page:

1. **Read all of it**, and list the claims that could be wrong: numbers, formulas, causes, "always" and "never", and procedures.
2. **Test each one** by calculation or against a source actually opened during the review. Prefer datasheets, application notes, standards bodies, and university material.
3. **Look for what is missing**: a hazard, a condition, or a limit that would change what a reader does.
4. **Log it below before editing.**
5. **Challenge the finding.** Ask what would make the original text right, such as a different current, frequency, or device. If a sensible reading makes it correct, qualify it instead of reversing it.
6. **Fix it, then search the whole notebook** for the same claim, including `content/docs/glossary.md` and `data/glossary.json`, which must match.
7. **Build with `make html`**, and commit by section so that the changes can be reviewed online.

A claim that cannot be settled stays as it is, and is logged as open. Do not rewrite for style. Keep the notebook's exploratory tone.

| Severity | Meaning |
|----------|---------|
| Unsafe | Following it could hurt someone or start a fire. Fix or withdraw at once, and tell the owner. |
| Wrong | False as stated |
| Misleading | True only under conditions that are not given |
| Imprecise | Right idea, loose number or term |

Record pages where nothing was found too. Without them there is no error rate.

## Order

### Session 1: Pilot

About 25 pages, to measure the error rate before deciding how deep to go:

- All 7 files in `measurement/safety-high-energy/`
- `debugging/tools-and-fixtures/`: `isolation-transformer.md`, `variac.md`, `dim-bulb-tester.md`
- `design-development/ideation-and-requirements/power-source-selection.md`, for lithium batteries
- The other 5 or so main pages in `audio-signal/power-amp-evolution/`, already checked in part
- About 10 more, chosen across Fundamentals, Analog, Digital, Embedded, and Radio & RF, favoring pages with many numbers

Then report errors per page by severity and section, and **stop for a decision** on the rest.

### After the Pilot

This follows the vetting plan's order, except that Audio & Signal moves up, because the amplifier book depends on it.

| Order | Section | Files |
|-------|---------|-------|
| 1 | Measurement & Test | 74 |
| 2 | Debugging, Failure & Repair | 23 |
| 3 | Fundamentals | 54 |
| 4 | Analog Electronics | 24 |
| 5 | Audio & Signal Processing | 38 |
| 6 | Radio & RF, in a session of its own | 82 |
| 7 | Digital Electronics | 25 |
| 8 | Embedded Systems | 47 |
| 9 | Design & Development | 81 |
| 10 | Retro & Legacy Systems | 23 |
| 11 | Architecture & Abstraction | 36 |

Also check the 2 appendix files with Fundamentals, since they hold the formula reference, and the glossary alongside each section.

## Leads

Noticed in passing on 2026-12-28 and **not checked**. Treat them as questions.

- [ ] `radio-rf/` — a search found no page on RF exposure limits or RF burns. Is that a gap?
- [ ] `analog/biasing-operating-points/operating-regions.md`, *Crossover Distortion* — says that both transistors are slightly off in Class AB. That describes Class B, or too little bias.
- [ ] `audio-signal/power-amp-evolution/class-ab-output-stage.md` — gives 10–50 mA of quiescent current as typical. The amplifier book's running example needs 118 mA for its emitter resistors. Which stages does the range describe?
- [ ] Same page — idle power is given as V_CC × I_Q. With split supplies, is V_CC one rail or both?
- [ ] Same page — "nearly identical to Class B" at full power is followed by "50–65%" in practice. Are those the same condition?
- [ ] `audio-signal/practical-signal-reality/measurement-and-perception.md` — the reason given for THD at 1 kHz hiding crossover distortion, a measurement filter, needs checking.

## Progress

| Section | Pages checked | Unsafe | Wrong | Misleading | Imprecise |
|---------|---------------|--------|-------|------------|-----------|
| Pilot | 0 | | | | |

## Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Class D Switching*, *Pulse-Based Encoding* | Dead-time distortion is worst at low levels | Mostly hidden below the ripple current, worst just above it | International Rectifier AN-1071, pages 9–10; calculation in the amplifier book | Misleading | Fixed |
| 2026-12-28 | *Class AB Output Stage* | 0.1–0.47 Ω emitter resistors drop 50–200 mV at full current | 0.5–2.4 V at 5 A | Ohm's law | Wrong | Fixed |
| 2026-12-28 | *Class AB Output Stage* and four others | Class AB removes crossover distortion | It reduces it | Calculation in the amplifier book | Wrong | Fixed |
| 2026-12-28 | *Refining Linear Amplifiers* | JFET inputs give lower distortion | Only against a plain bipolar pair | Calculation in the amplifier book; Douglas Self | Misleading | Fixed |

## Starting a Session

> Read `notes/model-review.md` and `content/docs/vetting-plan.md`, then run the pilot.
