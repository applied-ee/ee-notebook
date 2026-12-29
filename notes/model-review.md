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
8. **Write the before/after log** with `notes/before-after.py`, one file per session in `notes/changes/`, so that the owner can check every change.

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

**First pass finished on 2026-12-28:** all 11 sections, the appendix, and the glossary terms they touch. Next is the engineer's approval of the safety content, then the items under Open. The preface and home page were left out because they make no technical claims.

**Decided on 2026-12-28:** continue at full depth, starting with Measurement & Test. The engineer's approval of safety content waits until the whole review is finished.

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

Noticed in passing on 2026-12-28. All were answered during the pilot; see Findings.

- [x] `radio-rf/` — a search found no page on RF exposure limits or RF burns. Is that a gap?
- [x] `analog/biasing-operating-points/operating-regions.md`, *Crossover Distortion* — says that both transistors are slightly off in Class AB. That describes Class B, or too little bias.
- [x] `audio-signal/power-amp-evolution/class-ab-output-stage.md` — gives 10–50 mA of quiescent current as typical. The amplifier book's running example needs 118 mA for its emitter resistors. Which stages does the range describe?
- [x] Same page — idle power is given as V_CC × I_Q. With split supplies, is V_CC one rail or both?
- [x] Same page — "nearly identical to Class B" at full power is followed by "50–65%" in practice. Are those the same condition?
- [x] `audio-signal/practical-signal-reality/measurement-and-perception.md` — the reason given for THD at 1 kHz hiding crossover distortion, a measurement filter, needs checking.

## Progress

| Section | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| Safety & High Energy | 7 | 6 | 3 | 6 | 4 | 2.7 |
| Debugging fixtures | 3 | 3 | 4 | 2 | 1 | 3.3 |
| Power Source Selection | 1 | 2 | 2 | 1 | 0 | 5.0 |
| Power amplifiers | 8 | 0 | 3 | 3 | 4 | 1.2 |
| Fundamentals | 2 | 0 | 1 | 1 | 1 | 1.5 |
| Analog | 2 | 0 | 4 | 1 | 1 | 3.0 |
| Digital | 2 | 0 | 4 | 3 | 1 | 4.0 |
| Embedded | 2 | 0 | 2 | 2 | 1 | 2.5 |
| Radio & RF | 2 | 0 | 3 | 0 | 1 | 2.0 |
| **Pilot total** | **29** | **11** | **26** | **19** | **14** | **2.4** |

The pilot ran on 2026-12-28. 26 of the 29 pages had at least one finding. Two problems, the re-earthed isolated circuit and the saturating transformer, appear on two pages each and are counted on both. Voltage & Energy Domain, the Safety section index, and *Lessons and Canonical Structure* had none, though the first and last have open questions below.

The rate is not a fair sample of the notebook. The pilot chose safety pages and pages dense with numbers, so expect fewer errors per page in the conceptual sections. Three of the eight amplifier pages had already been corrected once.

### Measurement & Test

| Subsection | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| Audio & Analog Circuits | 5 | 0 | 2 | 2 | 4 | 1.6 |
| Calibration & Confidence | 5 | 1 | 4 | 1 | 0 | 1.2 |
| Component Testing | 5 | 1 | 6 | 1 | 1 | 1.8 |
| Continuity & Connections | 5 | 0 | 2 | 2 | 0 | 0.8 |
| Digital Logic & Protocols | 6 | 0 | 3 | 2 | 3 | 1.3 |
| Noise, Interference & Grounding | 6 | 1 | 5 | 4 | 1 | 1.8 |
| Power Rails & Supplies | 7 | 1 | 1 | 1 | 1 | 0.6 |
| Probing Technique | 5 | 1 | 3 | 2 | 3 | 1.8 |
| Signals & Waveforms | 5 | 1 | 4 | 3 | 0 | 1.6 |
| Time, Frequency & Spectrum | 6 | 0 | 4 | 2 | 2 | 1.3 |
| Test Instruments | 11 | 5 | 13 | 7 | 2 | 2.5 |
| Section index | 1 | 0 | 0 | 0 | 0 | 0.0 |
| **Total** | **67** | **11** | **47** | **27** | **17** | **1.5** |

Run on 2026-12-28, after the pilot. Safety & High Energy was done in the pilot and is not repeated here. 48 of the 67 pages had at least one finding; 12 of the 67 are index pages, which make few claims.

### Debugging, Failure & Repair

| Subsection | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| Guides | 8 | 6 | 5 | 11 | 3 | 3.1 |
| Magnetics | 1 | 2 | 2 | 4 | 1 | 9.0 |
| Tools & Fixtures | 11 | 6 | 11 | 11 | 3 | 2.8 |
| **Total** | **20** | **14** | **18** | **26** | **7** | **3.2** |

Run on 2026-12-28. The three fixture pages checked in the pilot are not repeated. 19 of the 20 pages had at least one finding.

### Fundamentals

| Subsection | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| Thermal Reality and section index | 2 | 1 | 3 | 1 | 0 | 2.5 |
| Laws & First Principles | 8 | 1 | 0 | 3 | 3 | 0.9 |
| Signaling Models | 6 | 4 | 6 | 6 | 1 | 2.8 |
| Circuit Analysis | 5 | 1 | 1 | 4 | 2 | 1.6 |
| Passive Components | 5 | 6 | 3 | 2 | 0 | 2.2 |
| AC & Impedance | 4 | 0 | 4 | 3 | 2 | 2.2 |
| Magnetics in Practice | 7 | 1 | 11 | 5 | 3 | 2.9 |
| Electromechanical Devices | 5 | 6 | 3 | 7 | 1 | 3.4 |
| Semiconductors | 6 | 4 | 5 | 6 | 0 | 2.5 |
| Units, Notation & Measurement | 4 | 0 | 2 | 1 | 0 | 0.8 |
| **Total** | **52** | **24** | **38** | **38** | **12** | **2.2** |

Run on 2026-12-28. The two pages checked in the pilot are not repeated. 38 of the 52 pages had at least one finding; 10 of the 52 are index pages.

### Analog Electronics

| Subsection | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| Amplifiers & Gain Stages | 4 | 0 | 1 | 3 | 1 | 1.2 |
| Biasing & Operating Points | 4 | 0 | 2 | 4 | 0 | 1.5 |
| Filters & Frequency Behavior | 3 | 0 | 3 | 3 | 2 | 2.7 |
| Noise, Stability & Reality | 5 | 2 | 4 | 2 | 3 | 2.2 |
| Power & Regulation | 4 | 1 | 2 | 5 | 1 | 2.2 |
| Integrated Analog Devices | 1 | 0 | 1 | 1 | 0 | 2.0 |
| Section index | 1 | 0 | 0 | 0 | 0 | 0.0 |
| **Total** | **22** | **3** | **13** | **18** | **7** | **1.9** |

Run on 2026-12-28. The two pages checked in the pilot are not repeated. 16 of the 22 pages had at least one finding; 6 of the 22 are index pages.

### Audio & Signal Processing

| Subsection | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| Analog Front Ends | 4 | 1 | 2 | 3 | 2 | 2.0 |
| Audio Systems & Signal Chains | 4 | 1 | 3 | 1 | 1 | 1.5 |
| DSP Fundamentals | 4 | 0 | 2 | 3 | 3 | 2.0 |
| Modulation & Encoding | 4 | 0 | 3 | 2 | 2 | 1.8 |
| Practical Signal Reality | 4 | 0 | 2 | 3 | 2 | 1.8 |
| Sampling & Conversion | 4 | 0 | 2 | 2 | 1 | 1.2 |
| Signals & Waveforms | 4 | 0 | 1 | 0 | 1 | 0.5 |
| Power Amplifier Evolution | 1 | 0 | 0 | 0 | 0 | 0.0 |
| Section index | 1 | 0 | 0 | 0 | 0 | 0.0 |
| **Total** | **30** | **2** | **15** | **14** | **12** | **1.4** |

Run on 2026-12-28. The eight amplifier pages checked in the pilot are not repeated. 20 of the 30 pages had at least one finding; 9 of the 30 are index pages.

### Radio & RF

| Subsection | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| RF Fundamentals | 7 | 0 | 9 | 4 | 2 | 2.1 |
| Transmission Lines | 8 | 0 | 18 | 4 | 4 | 3.2 |
| Impedance Matching | 8 | 0 | 12 | 3 | 2 | 2.1 |
| Antennas | 9 | 0 | 6 | 2 | 3 | 1.2 |
| RF Layout & PCB Design | 9 | 0 | 9 | 1 | 2 | 1.3 |
| RF Components | 7 | 0 | 5 | 2 | 1 | 1.1 |
| Propagation | 7 | 1 | 3 | 2 | 3 | 1.3 |
| RF Test Instruments | 5 | 0 | 5 | 3 | 2 | 2.0 |
| Software-Defined Radio | 8 | 0 | 7 | 3 | 3 | 1.6 |
| RF Debugging | 4 | 0 | 4 | 3 | 0 | 1.8 |
| Practical RF Projects | 7 | 0 | 13 | 3 | 2 | 2.6 |
| Section index | 1 | 0 | 0 | 0 | 0 | 0.0 |
| **Total** | **80** | **1** | **91** | **30** | **24** | **1.8** |

Run on 2026-12-28. The two pages checked in the pilot are not repeated. 60 of the 80 pages had at least one finding.

### Digital Electronics

| Subsection | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| Logic Foundations | 3 | 0 | 0 | 2 | 3 | 1.7 |
| Sequential Logic | 4 | 0 | 5 | 5 | 2 | 3.0 |
| Timing & Synchronization | 4 | 0 | 6 | 3 | 5 | 3.5 |
| Data Transfer & Buses | 3 | 0 | 2 | 2 | 3 | 2.3 |
| Programmable Logic | 4 | 0 | 5 | 2 | 3 | 2.5 |
| When Digital Breaks Down | 4 | 0 | 5 | 3 | 3 | 2.8 |
| Section index | 1 | 0 | 0 | 0 | 0 | 0.0 |
| **Total** | **23** | **0** | **23** | **17** | **19** | **2.6** |

Run on 2026-12-28. The two pages checked in the pilot are not repeated. 16 of the 23 pages had at least one finding.

### Embedded Systems

| Subsection | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| Communication Interfaces | 9 | 0 | 15 | 6 | 5 | 2.9 |
| Embedded Reality | 4 | 1 | 4 | 3 | 2 | 2.5 |
| Firmware Structure | 5 | 0 | 5 | 3 | 3 | 2.2 |
| MCU Architecture | 4 | 0 | 2 | 2 | 2 | 1.5 |
| MPU & SBC Architecture | 11 | 0 | 3 | 3 | 3 | 0.8 |
| Peripherals & I/O | 4 | 1 | 5 | 1 | 2 | 2.2 |
| Real-Time Concepts | 3 | 0 | 1 | 0 | 2 | 1.0 |
| Toolchains & Debugging | 4 | 0 | 6 | 4 | 1 | 2.8 |
| Section index | 1 | 0 | 0 | 0 | 0 | 0.0 |
| **Total** | **45** | **2** | **41** | **22** | **20** | **1.9** |

Run on 2026-12-28. The two pages checked in the pilot are not repeated. 31 of the 45 pages had at least one finding.

### Design & Development

| Subsection | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| Ideation & Requirements | 8 | 1 | 3 | 2 | 0 | 0.8 |
| Proof of Concept | 7 | 2 | 2 | 6 | 1 | 1.6 |
| System Architecture | 7 | 0 | 2 | 7 | 1 | 1.4 |
| Schematic Design | 9 | 1 | 6 | 7 | 1 | 1.7 |
| Part Selection & Sourcing | 7 | 0 | 3 | 2 | 2 | 1.0 |
| PCB Layout & Physical Integration | 7 | 0 | 6 | 3 | 2 | 1.6 |
| Prototyping & Bring-Up | 7 | 5 | 3 | 6 | 3 | 2.4 |
| Validation & Verification | 7 | 1 | 4 | 1 | 0 | 0.9 |
| Iteration & Revision Control | 7 | 0 | 2 | 0 | 2 | 0.6 |
| Design for Manufacturing & Longevity | 7 | 1 | 4 | 1 | 0 | 0.9 |
| Project Retrospectives | 6 | 0 | 0 | 3 | 0 | 0.5 |
| Section index | 1 | 0 | 0 | 0 | 0 | 0.0 |
| **Total** | **80** | **11** | **35** | **38** | **12** | **1.2** |

Run on 2026-12-28. The one page checked in the pilot is not repeated. 48 of the 80 pages had at least one finding.

### Retro & Legacy Systems

| Subsection | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| Aging, Drift & Failure Modes | 1 | 5 | 0 | 2 | 1 | 8.0 |
| Design Constraints of Earlier Eras | 1 | 0 | 2 | 0 | 0 | 2.0 |
| Discrete-First Design Thinking | 1 | 0 | 1 | 3 | 0 | 4.0 |
| Electrical Assumptions | 1 | 4 | 1 | 1 | 0 | 6.0 |
| Legacy Signaling & Interfaces | 1 | 1 | 2 | 6 | 1 | 10.0 |
| Legacy Tooling Reference | 1 | 3 | 1 | 2 | 0 | 6.0 |
| Repair, Substitution & Reverse Engineering | 1 | 4 | 1 | 3 | 0 | 8.0 |
| Why Legacy Systems Matter | 1 | 1 | 1 | 0 | 1 | 3.0 |
| Interfacing Playbook | 7 | 6 | 20 | 6 | 4 | 5.1 |
| Testing & Troubleshooting | 7 | 9 | 3 | 7 | 0 | 2.7 |
| Section index | 1 | 0 | 0 | 0 | 0 | 0.0 |
| **Total** | **23** | **33** | **32** | **30** | **7** | **4.4** |

Run on 2026-12-28. 21 of the 23 pages had at least one finding.

### Architecture & Abstraction

| Subsection | Pages checked | Unsafe | Wrong | Misleading | Imprecise | Per page |
|---------|---------------|--------|-------|------------|-----------|----------|
| Abstraction Layers | 5 | 0 | 0 | 1 | 1 | 0.4 |
| Composition Patterns | 5 | 0 | 1 | 2 | 0 | 0.6 |
| Abstraction Leakage & Failure Propagation | 5 | 0 | 4 | 1 | 1 | 1.2 |
| Device-Level Thinking | 5 | 1 | 3 | 5 | 1 | 2.0 |
| System-Level Thinking | 5 | 1 | 3 | 3 | 2 | 1.8 |
| Practical Mental Models | 5 | 0 | 1 | 4 | 2 | 1.4 |
| Integrated Circuits as Layer-Spanning Artifacts | 5 | 0 | 2 | 2 | 0 | 0.8 |
| Section index | 1 | 0 | 0 | 0 | 0 | 0.0 |
| **Total** | **36** | **2** | **14** | **18** | **7** | **1.1** |

Run on 2026-12-28. 21 of the 36 pages had at least one finding.

### Before and After

Every change, old text and new, with the reason and a box to tick:

- [Pilot](changes/2026-12-28-pilot.md)
- [Measurement & Test](changes/2026-12-28-measurement.md)
- [Debugging, Failure & Repair](changes/2026-12-28-debugging.md)
- [Fundamentals](changes/2026-12-28-fundamentals.md)
- [Analog Electronics and Appendix](changes/2026-12-28-analog.md)
- [Audio & Signal Processing](changes/2026-12-28-audio.md)
- [Radio & RF](changes/2026-12-28-radio.md)
- [Digital Electronics](changes/2026-12-28-digital.md)
- [Embedded Systems](changes/2026-12-28-embedded.md)
- [Design & Development](changes/2026-12-28-design.md)
- [Retro & Legacy Systems](changes/2026-12-28-retro.md)
- [Architecture & Abstraction](changes/2026-12-28-architecture.md)
- [Invented measurements and formula display](changes/2026-12-28-examples-and-formulas.md)
- [First person removed](changes/2026-12-28-first-person.md)

## Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Class D Switching*, *Pulse-Based Encoding* | Dead-time distortion is worst at low levels | Mostly hidden below the ripple current, worst just above it | International Rectifier AN-1071, pages 9–10; calculation in the amplifier book | Misleading | Fixed |
| 2026-12-28 | *Class AB Output Stage* | 0.1–0.47 Ω emitter resistors drop 50–200 mV at full current | 0.5–2.4 V at 5 A | Ohm's law | Wrong | Fixed |
| 2026-12-28 | *Class AB Output Stage* and four others | Class AB removes crossover distortion | It reduces it | Calculation in the amplifier book | Wrong | Fixed |
| 2026-12-28 | *Refining Linear Amplifiers* | JFET inputs give lower distortion | Only against a plain bipolar pair | Calculation in the amplifier book; Douglas Self | Misleading | Fixed |
| 2026-12-28 | *Can I Probe Safely* | NCV confirms a breaker is off or a wire is dead before cutting | NCV can show voltage, never its absence | [Klein NCVT-7 instructions](https://data.kleintools.com/sites/all/product_assets/documents/instructions/klein/NCVT7_Instructions.pdf): voltage "could still be present"; [29 CFR 1910.333(b)(2)(iv)](https://www.law.cornell.edu/cfr/text/29/1910.333) requires testing the parts themselves | Unsafe | Fixed |
| 2026-12-28 | *Can I Probe Safely* | 0 V DC with an AC reading indicates induced voltage | A live mains conductor reads exactly that | Reasoning; [29 CFR 1910.333(b)(2)(iv)](https://www.law.cornell.edu/cfr/text/29/1910.333) | Unsafe | Fixed |
| 2026-12-28 | *Can I Probe Safely* | Check the meter on a live source before trusting it | Must be repeated after the test, or a meter that failed in between goes unnoticed | [Klein NCVT-7 instructions](https://data.kleintools.com/sites/all/product_assets/documents/instructions/klein/NCVT7_Instructions.pdf) (before and after); [29 CFR 1910.333(b)(2)(iv)](https://www.law.cornell.edu/cfr/text/29/1910.333) (over 600 V) | Misleading | Fixed |
| 2026-12-28 | *Can I Probe Safely* | If voltage is present, discharge through a resistor | Never says to disconnect the supply first | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Can I Probe Safely* | A blown fuse makes a meter read 0 V | The fuse is normally in the current path, not the voltage path | *Is My Instrument Rated for This?*, Caveats | Misleading | Fixed |
| 2026-12-28 | *Is My Instrument Rated* | CAT IV covers the primary side of a distribution transformer | That is medium voltage, thousands of volts. CAT IV is the low-voltage service | [Fluke multimeter guide](https://www.fluke.com/en-us/learn/blog/safety/multimeter-guide): CAT IV is "where low-voltage connection ... is made to utility power" | Unsafe | Fixed |
| 2026-12-28 | *Is My Instrument Rated* | Swap glass fuses for HRC before mains work | A fuse swap does not upgrade a meter, and voltage inputs are often unfused | Same page, Caveats; reasoning | Unsafe | Fixed |
| 2026-12-28 | *Isolation or Differential* | With the DUT isolated, clip the scope ground to circuit common | Omits that the clip earths the circuit again, so every other node becomes a shock hazard, and that an RCD/GFCI will not trip | [ESP on isolation transformers](https://sound-au.com/articles/iso-xfmr.htm) | Unsafe | Fixed |
| 2026-12-28 | *Isolation or Differential* | Undersized isolation transformers saturate and stop isolating | Core flux follows volts per hertz, not load. Overload overheats; the windings stay separate | Transformer EMF equation | Wrong | Fixed |
| 2026-12-28 | *Isolation or Differential* | Clipping ground to any node not at earth creates a short | Only if the circuit has another path to earth | Kirchhoff's current law | Misleading | Fixed |
| 2026-12-28 | *Isolation or Differential* | DMMs in some modes are earthed through the power cord | A battery-powered DMM has no power cord | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Isolation or Differential* | A differential reading that changes when reversed is a fault | It should change sign; only a change in magnitude is a fault | Definition of a differential input | Imprecise | Fixed |
| 2026-12-28 | *Automotive* | Put the fuse at the connector or the vehicle fuse box | A fuse at the device end leaves the feed wire unprotected against a short to chassis | [ABYC E-11 excerpts, 11.10.1.1.1](https://stroboflash.com/searaydocs_public/Electrical%20-%20Battery%20-%20Charging/Blue%20Sea/2010_ABYCexcerpts.pdf): within 7 in of the source (marine rule, same physics) | Unsafe | Fixed |
| 2026-12-28 | *Automotive* | Unidirectional TVS ahead of the reverse protection; reverse polarity is "blocked" | The TVS conducts forward and shorts the reversed battery through the fuse | [TI LM74700-Q1, 10.1.1.3](https://www.ti.com/document-viewer/lit/html/SNOSD17G/GUID-289C3604-723B-4C0E-83EF-113386470530) uses a bidirectional TVS that must survive reverse battery | Wrong | Fixed |
| 2026-12-28 | *Automotive* | 5–10 J covers a real load dump | About 24–76 J for unsuppressed pulses clamped at 36 V | Calculation; pulse values from [MCC AN0005](https://solutions.mccsemi.com/hubfs/AN0005%20Load%20Dump%20Part%201%20PDF%20June%202026_v002.pdf) | Wrong | Fixed |
| 2026-12-28 | *Automotive* | 18 V standoff TVS | Conducts during a 24 V jump start, which the page never mentions | [TI LM74700-Q1, 10.1.1.3](https://www.ti.com/document-viewer/lit/html/SNOSD17G/GUID-289C3604-723B-4C0E-83EF-113386470530): breakdown must exceed 24 V jump start and 35 V suppressed load dump | Misleading | Fixed |
| 2026-12-28 | *Automotive* | Suppressed load dump is about 40 V per ISO 7637-2; faults reach 80 V | 35 V, and now in ISO 16750-2; the same page says over 100 V | [TI LM74700-Q1, 10.1.1.3](https://www.ti.com/document-viewer/lit/html/SNOSD17G/GUID-289C3604-723B-4C0E-83EF-113386470530); [MCC AN0005](https://solutions.mccsemi.com/hubfs/AN0005%20Load%20Dump%20Part%201%20PDF%20June%202026_v002.pdf) | Imprecise | Fixed |
| 2026-12-28 | *ESD & Transients* | Unpowered ICs are more vulnerable because clamps have nowhere to send current | On-chip protection is designed for unpowered parts | [Sandia ESD tutorial](https://www.osti.gov/servlets/purl/1596218) | Misleading | Fixed |
| 2026-12-28 | *ESD & Transients* | ESD lasts microseconds and carries microjoules | HBM time constant is 150 ns; energy is 0.2 mJ at 2 kV and 11 mJ at 15 kV | RC and ½CV² with the page's own HBM values | Imprecise | Fixed |
| 2026-12-28 | *Isolation Transformer* | Ground clips can go on any point, and the DUT stays on a "floating reference" | Same omission as *Isolation or Differential*. The page also says never to earth the secondary, which the clip does | [ESP on isolation transformers](https://sound-au.com/articles/iso-xfmr.htm) | Unsafe | Fixed |
| 2026-12-28 | *Isolation Transformer* | Plug in the DUT and it floats | Some units bond secondary neutral to earth, so it does not | [Tripp Lite IS1000](https://www.farnell.com/datasheets/2355263.pdf): "Neutral to ground bonding at the secondary" | Unsafe | Fixed |
| 2026-12-28 | *Isolation Transformer* | Scope ground on a neutral-referenced node is a direct short across the line | Neutral is bonded to earth. It diverts load current through the scope; it is a line short only if hot and neutral are swapped | Same page, first paragraph of that section | Wrong | Fixed |
| 2026-12-28 | *Isolation Transformer* | In a combined variac and isolation unit the variable output is not isolated | Everything after the isolating winding is isolated, in either order | *Variac*, Options 1 and 2 | Wrong | Fixed |
| 2026-12-28 | *Isolation Transformer* | Undersized transformers saturate | As above | Transformer EMF equation | Wrong | Fixed |
| 2026-12-28 | *Isolation Transformer* | Plugged-in equipment has its circuit ground at mains neutral | Only without an isolated supply | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Variac* | Size by VA against the load | Current is the limit at every setting: a 10 A unit at 30 V gives 300 VA. No mention of an output fuse | [ESP on Variacs](https://sound-au.com/articles/variac.htm) | Misleading | Fixed |
| 2026-12-28 | *Variac* | Ramp large motors up from 30% | Induction motors can stall and burn out; it suits brushed motors | [ESP on Variacs](https://sound-au.com/articles/variac.htm): "not recommended" | Misleading | Fixed |
| 2026-12-28 | *Dim Bulb Tester* | 12 V version: fuse below the source's maximum | A car battery can supply hundreds of amps, so this allows a fuse far above the wire rating | Reasoning; [ABYC E-11 excerpts, 11.10.1.1.1](https://stroboflash.com/searaydocs_public/Electrical%20-%20Battery%20-%20Charging/Blue%20Sea/2010_ABYCexcerpts.pdf) | Unsafe | Fixed |
| 2026-12-28 | *Dim Bulb Tester* | Brightness is roughly proportional to current | At half current the filament is near 1700 K and almost dark, so a dark bulb does not mean low current | Calculation: I²R = kT⁴ with R ∝ T^1.2 | Wrong | Fixed |
| 2026-12-28 | *Power Source Selection* | Coin cells: "Safe" | A swallowed cell can kill a child; burns start within 2 hours | [CPSC, 88 FR 8692](https://www.govinfo.gov/content/pkg/FR-2023-02-09/html/2023-02356.htm) | Unsafe | Fixed |
| 2026-12-28 | *Power Source Selection* | To parallel Li-ion cells, match internal resistance | Omits matching voltage first. A full and an empty 30 mΩ cell exchange about 20 A | Ohm's law: 1.2 V / 60 mΩ | Unsafe | Fixed |
| 2026-12-28 | *Power Source Selection* | Coin cell energy density: Low | About 240 Wh/kg, above most Li-ion | [Panasonic CR2032](https://energy.panasonic.com/dam/master/pdf/en/datasheet/lithium/CR2032_Datasheet_EN.pdf): 225 mAh, 2.8 g | Wrong | Fixed |
| 2026-12-28 | *Power Source Selection* | Solar yields 50–70% of rating averaged over a day | 5 kWh/m² per day is 21% over 24 h, before losses | Calculation | Wrong | Fixed |
| 2026-12-28 | *Power Source Selection* | CC/CV to 4.2 V, with LFP listed as a lithium chemistry | LFP needs 3.5–3.65 V. A 4.2 V charger overcharges it | [TI SLUAAR1](https://www.ti.com/document-viewer/lit/html/SLUAAR1/GUID-4179A2DC-1E53-4720-82D2-A30D22B60009) | Misleading | Fixed |
| 2026-12-28 | *Single-Transistor Class A* | Real resistive-load stages reach 20–25% | 25% needs the speaker as the collector load, with DC in it. Capacitor-coupled, the ceiling is 8.6% | Calculation | Misleading | Fixed |
| 2026-12-28 | *Class B Push-Pull* | Dissipation scales with signal level | It peaks at about 40% of full power (4/π² of maximum output) | Calculation | Imprecise | Fixed |
| 2026-12-28 | *Class B Push-Pull* | The dead zone is a discontinuity needing infinite loop gain | Stage gain is near zero there, so loop gain vanishes where it is needed | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Class AB Output Stage* | Idle power is V_CC × I_Q | With split ±V_CC rails it is 2 × V_CC × I_Q | Calculation | Misleading | Fixed |
| 2026-12-28 | *Class AB Output Stage* | Quiescent current is typically 10–50 mA | Optimum bias drops about 26 mV per emitter resistor: 55 mA at 0.47 Ω, 118 mA at 0.22 Ω, 260 mA at 0.1 Ω | Calculation; amplifier book | Misleading | Fixed |
| 2026-12-28 | *Class AB Output Stage* | 78.5% and 50–65% both given for full power | The first is an ideal limit with no losses | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *The Complete Linear Architecture* | Loop gain reduces VAS clipping | A clipped stage has no gain left, so the loop is open | Definition of loop gain | Wrong | Fixed |
| 2026-12-28 | *The Fork* | Switches drop V_CE(sat) | Class D uses MOSFETs, which drop I × R_DS(on) | *Class D Switching* | Imprecise | Fixed |
| 2026-12-28 | *Class D Switching* | Audio near zero gives narrow pulses | Zero gives 50% duty; the negative peak gives narrow pulses | Same page, *Low idle power* | Wrong | Fixed |
| 2026-12-28 | *Refining Linear Amplifiers* | MOSFETs are inherently resistant to thermal runaway | R_DS(on) is a switching property. In linear mode below the inflection point, current rises with temperature | [onsemi AND8199](https://www.onsemi.com/pub/Collateral/AND8199-D.PDF) | Wrong | Fixed |
| 2026-12-28 | *Energy Over Time* | 11.1 Wh is nearly four times 3.6 Wh | 3.1 times | Calculation | Wrong | Fixed |
| 2026-12-28 | *Energy Over Time* | An inductor running hot after switch-off means poor flyback suppression | The stored energy goes into the switch, as a voltage spike | ½LI²: 5 µJ in the page's example | Misleading | Fixed |
| 2026-12-28 | *Diodes* | High forward voltage under load suggests overheating | Heat lowers V_f. High V_f suggests too much current | Same page, −2 mV/°C | Imprecise | Fixed |
| 2026-12-28 | *Linear Regulators* | In dropout, reduce the input-output differential | That makes it worse | Definition of dropout | Wrong | Fixed |
| 2026-12-28 | *Linear Regulators* | Too much ESR only slows transient response | It can also cause oscillation | [TI SLVA115A](https://www.ti.com/lit/an/slva115a/slva115a.pdf): 0.1–20 Ω window | Misleading | Fixed |
| 2026-12-28 | *Frequency Response* | A 100 MHz scope reads a 50 MHz signal 3 dB low | 1.0 dB low; it is 3 dB at 100 MHz | Calculation | Wrong | Fixed |
| 2026-12-28 | *Frequency Response* | Cable capacitance and a 10 kΩ load set a 50 kHz cutoff | The source impedance sets it | Calculation: parallel R | Wrong | Fixed |
| 2026-12-28 | *Frequency Response* | A capacitor's series resonance amplifies noise | Series resonance is the impedance minimum. Parallel resonance between capacitors is the problem | *Decoupling at RF* | Wrong | Fixed |
| 2026-12-28 | *Frequency Response* | Step overshoot indicates gain peaking | Q between 0.5 and 0.707 overshoots with no peaking (Butterworth: 4.3%) | Calculation | Imprecise | Fixed |
| 2026-12-28 | *Logic Families* | CMOS noise margin at 5 V is 2.5 V | About 1.25 V guaranteed at 4.5 V; V_IL is 1.35 V, not mid-supply | [TI SN74HC04](https://www.ti.com/lit/ds/symlink/sn74hc04.pdf) | Wrong | Fixed |
| 2026-12-28 | *Logic Families* | 74HCT245 drives 24 mA | 6 mA | [TI SN74HCT245](https://www.ti.com/lit/ds/symlink/sn74hct245.pdf) | Wrong | Fixed |
| 2026-12-28 | *Logic Families* | SPI needs bidirectional level shifting | Each SPI line has one direction | Definition of MOSI/MISO | Wrong | Fixed |
| 2026-12-28 | *Logic Families* | The hazard is the 3.3 V chip powering up first | It is the 5 V chip powering up first | The sentence contradicts itself | Wrong | Fixed |
| 2026-12-28 | *Logic Families* | 74HC replaces 74LS in most applications | Not when driven by TTL: 2.4 V output against a V_IH of 3.15 V. That is what HCT is for | [TI SN74HC04](https://www.ti.com/lit/ds/symlink/sn74hc04.pdf) | Misleading | Fixed |
| 2026-12-28 | *Signal Integrity Basics* | AC termination RC must far exceed the bit period | Works for DC-balanced signals such as clocks, not random data | [Howard Johnson](https://sigcon.com/Pubs/news/2_24.htm) | Misleading | Fixed |
| 2026-12-28 | *Signal Integrity Basics* | Thevenin termination draws less DC | Halves peak driver current but draws divider current all the time: 16.5 mA at 3.3 V | Calculation | Misleading | Fixed |
| 2026-12-28 | *Signal Integrity Basics* | 1 ns > 2 × 0.5 ns | They are equal | Arithmetic | Imprecise | Fixed |
| 2026-12-28 | *SPI & I2C* | Wrong SPI mode can swap MSB and LSB | Mode shifts data; bit order is a separate setting | Definition of CPOL/CPHA | Wrong | Fixed |
| 2026-12-28 | *SPI & I2C* | Any number of I2C devices if addresses differ | Bus capacitance limits it: 4.7 kΩ at 100 kHz allows about 250 pF | [TI SLVA689](https://www.ti.com/lit/an/slva689/slva689.pdf); calculation | Misleading | Fixed |
| 2026-12-28 | *Determinism & Timing* | RapiTime is a static analysis tool | It is a hybrid of measurement and static analysis | [Rapita](https://www.rapitasystems.com/products/rapitime) | Wrong | Fixed |
| 2026-12-28 | *Determinism & Timing* | ±1 µs of audio jitter is significant | It is ruinous at the converter: 44 dB SNR at 1 kHz. Buffered I2S hides ISR jitter from the DAC | Calculation | Misleading | Fixed |
| 2026-12-28 | *Determinism & Timing* | Worst jitter is the sum of higher-priority ISRs | Each can fire more than once, and masked interrupts add blocking time | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Free-Space Path Loss* | −75 dBm at 10 m is 15 dB below FSPL | 40 dB below, with the page's own link budget | Calculation: +20 +3 −60 +2 = −35 dBm | Wrong | Fixed |
| 2026-12-28 | *Free-Space Path Loss* | 3 m of RG-174 loses 3 dB at 2.4 GHz | About 5 dB | [Fairview RG174](https://www.fairviewmicrowave.com/content/dam/infinite-electronics/product-assets/fairview-microwave/product-datasheets/RG174.pdf), 32 dB/100 ft at 1 GHz, scaled by √f | Imprecise | Fixed |
| 2026-12-28 | *RF Capacitors & Inductors* | Capacitor SRF table | 2 to 10 times too high for most entries. 100 nF at 100–250 MHz needs 4–25 pH of ESL | [AVX, Parasitic Inductance of MLCCs](https://kyocera-avx.com/docs/techinfo/CeramicCapacitors/parasitc.pdf): 870 pH (0603), 1050 pH (0805); calculation | Wrong | Fixed |
| 2026-12-28 | *RF Capacitors & Inductors* | Q of 100 loses 1% per cycle | 6.3%. The definition is missing a factor of 2π | Definition of Q | Wrong | Fixed |

### Measurement & Test Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Gain Structure* | Most DMMs are accurate to a few hundred kHz | Handhelds are usually good to about 1 kHz, better ones to 20–100 kHz | [Fluke 87V specifications](https://www.farnell.com/datasheets/2830418.pdf): 20 kHz at best; *Digital Multimeter* | Wrong | Fixed |
| 2026-12-28 | *Gain Structure* | A single-5 V op-amp clips at 0.2 V and 4.5 V | Depends on the part. An LM358 stops about 1.5 V below the positive rail | [TI LM358](https://www.ti.com/lit/ds/symlink/lm358.pdf) | Imprecise | Fixed |
| 2026-12-28 | *Gain Structure* | True RMS meters are right on any waveshape | Only within their bandwidth and crest factor | *Digital Multimeter*, Caveats | Imprecise | Fixed |
| 2026-12-28 | *Sensor Output* | Use a 4-wire connection for long bridge cables | A full bridge already needs four wires. Sensing the excitation makes six | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Sensor Output* | A covered phototransistor reads near 0 V | Only with the load at the emitter. With a pull-up at the collector it reads high | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Sensor Output* | Look up the thermocouple voltage, then add the cold-junction temperature | Convert the cold junction to millivolts, add, then look up. The shortcut is 1.5 °C out for type K at 500 °C | Calculation with NIST coefficients | Imprecise | Fixed |
| 2026-12-28 | *Sensor Output* | Below 4 mA or above 20 mA is a fault | Loops following NAMUR NE43 use 3.6 to 21 mA | [TI TIDUC03](https://ti.com/lit/pdf/tiduc03) | Imprecise | Fixed |
| 2026-12-28 | *THD & Noise Floor* | Drive full scale and probe the output | Says nothing about a dummy load, or that neither speaker terminal of a bridge-tied amplifier is ground, so a scope clip shorts one half | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Measurement Artifact* | AC on a "dead" circuit is likely a ghost voltage; if LoZ removes it, it was a phantom | Must be treated as live until proven otherwise. Also on *Digital Multimeter* | Same rule as *Can I Probe Safely* | Unsafe | Fixed |
| 2026-12-28 | *Calibration & Compensation* | Self-calibration adjusts timebase accuracy | It corrects the internal signal path. Nothing inside the scope is a better clock to compare with | [Tektronix TBS1000C manual](https://people.ece.ubc.ca/eng-services/files/manuals/Man_DSO_TEK-TBS1000C.pdf) | Wrong | Fixed |
| 2026-12-28 | *Instrument Accuracy* | A 2000-count meter resolves 1 mV on a 4 V range | It resolves 1 mV on a 2 V range, and reads 5 V as 5.00 | Arithmetic | Wrong | Fixed |
| 2026-12-28 | *Measurement Uncertainty* | A 3½-digit meter shows 4.000 V, or 3.3021 V | Needs more than 4000 counts, or more than 33,000 | Arithmetic | Wrong | Fixed |
| 2026-12-28 | *Measurement Uncertainty* | A 0.1% gap between scope and counter is timebase accuracy | That is 1000 ppm, twenty times a 50 ppm timebase | Calculation | Wrong | Fixed |
| 2026-12-28 | *Measurement Uncertainty* | Trust scope timing to 0.01% | On short intervals the sample spacing dominates: 1 ns in 10 ns is 10% | Calculation | Misleading | Fixed |
| 2026-12-28 | *ESR, Leakage & Gain* | Leakage test: apply rated voltage through a meter | No series resistor for the charging surge, no discharge afterwards. "5 RC" does not describe leakage settling either | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *ESR, Leakage & Gain* | ESR falls with lower voltage rating | The reverse: 1000 µF is 28–30 mΩ at 16 V and 16 mΩ at 50 V | [Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf) | Wrong | Fixed |
| 2026-12-28 | *ESR, Leakage & Gain* | BC547 gain is 100–300, and above 500 suggests leakage | 110–800 by grade. A healthy BC547C is 420–800 | [onsemi BC547](https://www.onsemi.com/download/data-sheet/pdf/bc546-d.pdf) | Wrong | Fixed |
| 2026-12-28 | *Actual Value* | Electrolytics are −20/+80% | ±20%. −20/+80% is Y5V ceramic | [Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf) | Wrong | Fixed |
| 2026-12-28 | *Actual Value* | Test 1–100 nH inductors at 1 MHz | 10 nH is only 63 mΩ at 1 MHz | Calculation | Misleading | Fixed |
| 2026-12-28 | *Within Tolerance* | Electrolytics are −20/+80% | As above | [Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf) | Wrong | Fixed |
| 2026-12-28 | *Within Tolerance* | A ±20% capacitor moves RC and LC corners by ±20% | RC: +25% / −17%. LC goes as the square root: +12% / −9% | Calculation | Wrong | Fixed |
| 2026-12-28 | *Dead or Alive* | A short is the commonest electrolytic failure | Rising ESR is, according to *ESR Meter*. The matching claim about open inductors has no source | Contradiction inside the notebook | Wrong | Fixed |
| 2026-12-28 | *Dead or Alive* | The ohms test shows charging down to 1 nF | 1 nF into 10 MΩ takes 10 ms. About 100 nF is the practical limit | Calculation | Imprecise | Fixed |
| 2026-12-28 | *Intermittent Connection* | MIN/MAX catches dropouts too fast for the beeper | The beeper is faster: 1 ms against 100 ms | [Fluke 87V manual](https://www.artisantg.com/info/fluke_87v_manual_202410892419.pdf) | Wrong | Fixed |
| 2026-12-28 | *Short Between Nets* | "Short that remains after removing a component was in that component" | Backwards, and the same sentence contradicts itself | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Short Between Nets* | Compare resistances to find the short | The differences are milliohms: 25 mm of 0.25 mm trace is 50 mΩ. An ordinary DMM cannot see them | Calculation | Misleading | Fixed |
| 2026-12-28 | *Joint Contact* | Measure joints in continuity or ohms mode | Never says to remove power first | [Fluke 87V manual](https://www.artisantg.com/info/fluke_87v_manual_202410892419.pdf): "turn circuit power off" | Misleading | Fixed |
| 2026-12-28 | *Speed Failures* | 170 ps per cm | 65 ps per cm. 165 ps is per inch | Calculation from the page's 6.5 ns/m | Wrong | Fixed |
| 2026-12-28 | *Speed Failures* | Critical length table: 15 cm at 1 ns | 2.6 cm by the page's own rule. Every row is six times too long, on the unsafe side for the design | Calculation | Wrong | Fixed |
| 2026-12-28 | *Clock-Data Alignment* | A few centimeters of trace adds nanoseconds | 5 cm adds 0.3 ns | Calculation | Wrong | Fixed |
| 2026-12-28 | *Device Responding* | NACK on data bytes means a problem | A controller always NACKs the last byte of a read | [TI SLVA704](https://embedded.fel.cvut.cz/sites/default/files/kurzy/ETC22/Prednasky_ETC22_D/slva704___Understanding_IIC_Bus_I2C_.pdf) | Misleading | Fixed |
| 2026-12-28 | *Device Responding* | Logic analyzers have fixed thresholds | Many are adjustable | *Logic Analyzer* | Imprecise | Fixed |
| 2026-12-28 | *Logic Levels* | Covers 3.3 V driving 5 V only | The other direction can destroy a 3.3 V input that is not 5 V tolerant | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Logic Levels* | Threshold table at 5 V and 1.8 V | Mixes conditions. 4.4 V is at 4.5 V supply and 20 µA; HC V_IL is 1.35 V at 4.5 V; 1.2 V is at 1.65 V supply | [TI SN74HC04](https://www.ti.com/lit/ds/symlink/sn74hc04.pdf); [TI SN74LVC1G04](https://www.ti.com/lit/ds/symlink/sn74lvc1g04.pdf) | Imprecise | Fixed |
| 2026-12-28 | *Bus Activity* | Clock without data means the target is not responding | Only on MISO. On I2C the controller sends the address itself | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Ground Loop* | Fix a loop with a mains isolation transformer that "breaks earth ground" | Most pass earth through, so the loop stays. Defeating that is lifting the safety earth, which the page forbids | *Isolation Transformer*; reasoning | Unsafe | Fixed |
| 2026-12-28 | *Ground Loop* | Over 100 mV between grounds: wiring issues | No upper limit. Volts can mean a missing earth, so stop | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Conducted or Radiated* | Above 30 MHz, radiated coupling dominates at bench distances | The near field reaches λ/2π: 1.6 m at 30 MHz, 5 cm at 1 GHz. On a board it is nearly all near-field | Calculation | Wrong | Fixed |
| 2026-12-28 | *EMI/EMC Reality* | 1 MHz with 1 ns edges is worse than 100 MHz with 10 ns edges | The second clock cannot exist: its period is 10 ns. Above the knee, harmonics scale as clock frequency over rise time | Calculation | Wrong | Fixed |
| 2026-12-28 | *EMI/EMC Reality* | A series resistor slows edges without affecting timing | It adds delay: 100 Ω into 15 pF is 1.5 ns | Calculation | Imprecise | Fixed |
| 2026-12-28 | *Noise Source* | Supply frequency means conducted, clock frequency radiated, data-dependent ground bounce | Frequency identifies the source, not the path. The page says so itself | Same page, Tips | Wrong | Fixed |
| 2026-12-28 | *Noise Source* | A loop probe peaks when perpendicular to the current | It peaks when the loop lies in line with the trace. Perpendicular is the null | Geometry of the field around a wire | Wrong | Fixed |
| 2026-12-28 | *Noise Source* | Noise at 50/60 Hz is magnetic coupling | Often electric: 1 pF to 120 V mains puts 0.45 V on a 10 MΩ node. Also on *Ground Loop* and *Harmonics* | Calculation | Misleading | Fixed |
| 2026-12-28 | *Noise Source* | For 100/120 Hz ripple, check capacitor ESR | Check capacitance first: 1000 µF is 1.3 Ω at 120 Hz against tens of milliohms of ESR. The ripple is a sawtooth, not a sine | Calculation; [Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf) | Misleading | Fixed |
| 2026-12-28 | *Shielding & Rerouting* | 100 nF works best at 5–10 MHz, 10 nF at 15–30, 1 µF at 1–3 | About 16–25, 50–80 and 5–8 MHz for surface-mount parts | [AVX X7R](https://www.komponenten.es.aau.dk/fileadmin/komponenten/Data_Sheet/Generelle/X7R.pdf): 100 nF dips near 17 MHz; calculation | Wrong | Fixed |
| 2026-12-28 | *Shielding & Rerouting* | Parallel several capacitor values for broadband filtering | Can create anti-resonance peaks | *Decoupling at RF*; *EMI/EMC Reality*, Caveats | Misleading | Fixed |
| 2026-12-28 | *Bulk Cap & Battery* | Holdup test: scope the input before the regulator | On a mains supply that puts an earthed clip on the line side | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Bulk Cap & Battery* | 10 µF should be below 1 Ω | *ESR, Leakage & Gain* says 1–5 Ω. Both can be right: it depends on the series | [Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf): 0.34 Ω for a low-impedance part | Misleading | Fixed |
| 2026-12-28 | *Current Draw* | Meter shunts are 0.1–1 Ω on low ranges | About 2 Ω on mA and 100 Ω on µA ranges | [Fluke 87V specifications](https://www.farnell.com/datasheets/2830418.pdf) | Wrong | Fixed |
| 2026-12-28 | *Voltage Under Load* | A static drop can mean too little bulk capacitance | Only if rectifier ripple dips into dropout | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Probe Selection* | 1× probe: 300 V | 150 V on the 1× setting | [Tektronix P2220](https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/P2220_P2221_Datasheet.pdf) | Unsafe | Fixed |
| 2026-12-28 | *Probe Selection* | Differential probes: up to 1 GHz, 600–1500 V common mode | Not in one probe. A 1 GHz model allows ±35 V | [Tektronix TDP1000](https://xDevs.com/doc/Tektronix/TDP1000/TDP1000-TDP0500-P6251-Probe-Datasheet-51W1999710.pdf) | Misleading | Fixed |
| 2026-12-28 | *Circuit Loading* | Source below 1/10 of the meter impedance keeps error under 1% | It gives 9%. 1% needs 1/100, or 100 kΩ. The page's own table shows this | Calculation | Wrong | Fixed |
| 2026-12-28 | *Circuit Loading* | A 100 kΩ source with a 15 pF probe attenuates audio | 0.15 dB at 20 kHz | Calculation | Wrong | Fixed |
| 2026-12-28 | *Circuit Loading* | pH probes are 10 MΩ, so the meter reads half | 10 MΩ to 1 GΩ, so it may read almost nothing | [TI LMP7721](https://www.ti.com/lit/ds/symlink/lmp7721.pdf) | Imprecise | Fixed |
| 2026-12-28 | *Ground Connection* | Ringing that changes frequency with the ground lead is partly real | That is the mark of the probe: the lead sets the frequency | Calculation: 106 to 150 MHz for half the lead | Wrong | Fixed |
| 2026-12-28 | *Ground Connection* | The lead's impedance peaks at resonance | It is a series resonance: the response peaks | Circuit theory | Imprecise | Fixed |
| 2026-12-28 | *Probe Bandwidth* | A 5 ns edge needs 500 MHz | 190 MHz gives 3%. The 5× rule belongs to the clock frequency, not the knee | [Keysight 5989-5733EN](https://xdevs.com/doc/HP_Agilent_Keysight/5989-5733EN%20English%20_%202014-04-23%20_%20PDF%202.72%20MB%20c20140920%20%5B13%5D.pdf) | Misleading | Fixed |
| 2026-12-28 | *Probe Bandwidth* | Over 60% low at twice the bandwidth | 55% single-pole, 75% Gaussian | Calculation | Imprecise | Fixed |
| 2026-12-28 | *Signal Present* | Trace audio with a speaker or headphones and a 1–10 µF capacitor | No capacitor voltage rating and no limit on the circuit. Valve and mains-connected stages carry hundreds of volts, and the charging thump goes to the ears | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Signal Present* | Same method works on every stage | 8 Ω shorts out a preamp stage. It needs an amplifier | *Signal Tracer*; calculation | Misleading | Fixed |
| 2026-12-28 | *Signal Present* | True RMS DMMs reach 1 MHz | Up to 20–100 kHz for handhelds | [Fluke 87V specifications](https://www.farnell.com/datasheets/2830418.pdf) | Wrong | Fixed |
| 2026-12-28 | *Signal Tracing* | Op-amp inputs at the negative rail mean it lost its positive supply | Normal for a grounded single-supply stage | [TI LM358](https://www.ti.com/lit/ds/symlink/lm358.pdf): input range includes V− | Wrong | Fixed |
| 2026-12-28 | *Signal Tracing* | Inject a signal at each stage | Needs a DC-blocking capacitor, or the generator's 50 Ω shifts the bias and sees the stage's DC | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Distortion & Clipping* | Slew limiting rounds the edges | It makes straight ramps, and turns a sine into a triangle. Rounding is limited bandwidth | Definition of slew rate | Wrong | Fixed |
| 2026-12-28 | *Distortion & Clipping* | AC coupling can hide clipping | Flat tops stay flat. What is lost is which voltage they sit at | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Distortion & Clipping* | Sample at 5× the signal frequency | That reaches only the second harmonic. The fifth needs more than 10× | Nyquist | Misleading | Fixed |
| 2026-12-28 | *Jitter* | A PLL cleans input jitter within its loop bandwidth | Backwards: it follows the input inside the bandwidth and filters outside it | [TI SCAA113](https://www.ti.com/lit/pdf/scaa113); *Clocks* | Wrong | Fixed |
| 2026-12-28 | *Jitter* | Triggering on the preceding edge shows cycle-to-cycle jitter | It shows period jitter | Same page, definitions | Wrong | Fixed |
| 2026-12-28 | *Jitter* | Trigger on the edge and read the width of the band | The trigger edge itself looks clean. Read a later edge | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Clock Frequency* | Over 1000 ppm or 1% off: wrong load capacitors | Going from 18 to 8 pF moves a typical crystal about 170 ppm. 1% is another crystal or an internal RC oscillator | Calculation: 10 fF motional, 5 pF shunt | Wrong | Fixed |
| 2026-12-28 | *Clock Frequency* | Period is more accurate than frequency | They are the same measurement. More cycles is what helps | Arithmetic | Imprecise | Fixed |
| 2026-12-28 | *Rise & Fall Time* | The −3 dB knee is 0.5/t_rise | The −3 dB point is 0.35/t_rise. The knee is 0.5/t_rise. The two are used as one across four pages | Keysight 5989-5733EN, as above | Wrong | Fixed |
| 2026-12-28 | *Actual Bandwidth* | Get bandwidth from the step response | Only for a small step. At 0.3 V/µs, a 5 V step suggests 26 kHz whatever the bandwidth | [TI LM358](https://www.ti.com/lit/ds/symlink/lm358.pdf); calculation | Misleading | Fixed |
| 2026-12-28 | *Harmonics* | Flat-top has wider bins | Bin width is set by record length. The peak is wider | FFT definition | Imprecise | Fixed |
| 2026-12-28 | *Electronic Load* | Set CV to 3.0 V to discharge a battery to cutoff | The load pulls the cell straight to 3.0 V: 24 A from a full 50 mΩ cell. Use constant current with a cutoff | Calculation; [GW Instek](https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/Instek-ElectricVehicleBatteryTest.pdf) starts in CC | Unsafe | Fixed |
| 2026-12-28 | *ESR Meter* | Discharge with 100 Ω | At 400 V that is 4 A and 1600 W. A small resistor can burn open and leave the capacitor charged. No check afterwards | Calculation; *Can I Probe Safely*: 1–10 kΩ, 5–25 W | Unsafe | Fixed |
| 2026-12-28 | *Oscilloscope* | Use CH1 − CH2 when neither side is ground-referenced | The page never says the ground clips are earthed, so clipping one to that circuit is a short | *Isolation or Differential* | Unsafe | Fixed |
| 2026-12-28 | *Digital Multimeter* | The CAT category matters more than the voltage | Both must be met. CAT III-300V is not safe at 480 V. Also on *Instrument Ratings*, missed in the pilot | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Current Measurement* | Clamps and probes are safe on existing wiring | Scope current probes are for insulated wire, and splitting a mains cord exposes conductors | [Tektronix TCP0030 manual](https://valuetronics.com/cdn/shop/files/Tektronix_TCP0030_Instruction_Manual.pdf): "Do not put uninsulated conductors in the probe" | Unsafe | Fixed |
| 2026-12-28 | *Current Measurement* | A short circuit has normal voltage | It pulls the voltage down | Ohm's law | Wrong | Fixed |
| 2026-12-28 | *Current Measurement* | Burden voltage makes a device run longer than expected | It hides current, so real life is shorter than predicted | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Current Measurement* | A shunt works at any frequency | 5 nH in a 10 mΩ shunt takes over above 320 kHz | Calculation | Misleading | Fixed |
| 2026-12-28 | *Current Measurement* | Use the µA range for sleep current | A 50 mA wake-up burst drops 5 V in a 100 Ω shunt and resets the board | Calculation | Misleading | Fixed |
| 2026-12-28 | *Current Measurement* | A 5 A USB charger giving 3 A is a limit or cable drop | Usually the cable: above 3 A it must be electronically marked | [TI SSZTBJ8](https://ti.com/lit/pdf/ssztbj8) | Misleading | Fixed |
| 2026-12-28 | *Current Measurement* | Burden voltage is 10–200 mV | Up to 720 mV at 400 mA | [Fluke 87V specifications](https://www.farnell.com/datasheets/2830418.pdf): 1.8 mV/mA | Imprecise | Fixed |
| 2026-12-28 | *Digital Multimeter* | ±28 mV at 5 V is ±0.85% at 3.3 V | The error at 3.3 V is ±19.5 mV, or 0.6% | Calculation | Wrong | Fixed |
| 2026-12-28 | *Digital Multimeter* | 3.28 V at ±(0.7% + 5) means 3.23 to 3.33 V | 3.25 to 3.31 V | Calculation | Wrong | Fixed |
| 2026-12-28 | *Frequency Counter* | Rubidium and cesium are 0.0001 ppb, both primary standards | Rubidium is 0.05 ppb and ages; cesium 0.0005 ppb. Only cesium is primary | [SRS FS725](https://www.thinksrs.com/downloads/pdfs/catalog/FS725c.pdf); [5071A](https://ilrs.gsfc.nasa.gov/docs/timing/HP5071A.pdf) | Wrong | Fixed |
| 2026-12-28 | *Frequency Counter* | 47 ppm high means 1 pF too little load | Typically 9–25 ppm per pF, so 2–5 pF | Calculation | Wrong | Fixed |
| 2026-12-28 | *Frequency Counter* | 1.6% baud error breaks long packets | A UART resynchronizes on every start bit. The drift is 15% of a bit per frame, within tolerance | Calculation; *UART* | Wrong | Fixed |
| 2026-12-28 | *LCR Meter* | 10 µF at 1 kHz may be 4 µF at 100 kHz from dielectric rolloff | X7R loses about 7%. DC bias does the rest | [AVX X7R](https://www.komponenten.es.aau.dk/fileadmin/komponenten/Data_Sheet/Generelle/X7R.pdf) | Wrong | Fixed |
| 2026-12-28 | *LCR Meter* | Series and parallel models agree at intermediate impedance | They agree when loss is low: C_s = C_p(1 + D²) | Circuit theory | Wrong | Fixed |
| 2026-12-28 | *LCR Meter* | Connect the capacitor and measure | Never says to discharge it first | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Logic Analyzer* | A 1.4 V threshold on 1.8 V logic reads stuck high | The risk is highs being missed, so stuck low | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Logic Analyzer* | 12 MSa/s on a 10 MHz clock is just above Nyquist | Below it. Nyquist needs over 20 MSa/s | Nyquist | Wrong | Fixed |
| 2026-12-28 | *Logic Analyzer* | Connect and capture | Omits input voltage limits, and that a USB analyzer ties the circuit's ground to the PC | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Oscilloscope* | 3% low at 70% of bandwidth | 15–18% low | Calculation | Wrong | Fixed |
| 2026-12-28 | *ESR Meter* | The meter needs enough capacitive reactance | It needs little. The next sentence says so | Contradiction on the page | Wrong | Fixed |
| 2026-12-28 | *ESR Meter* | Datasheet ESR is usually at 120 Hz | Low-impedance series give 100 kHz values | [Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf) | Imprecise | Fixed |
| 2026-12-28 | *Bench Power Supply* | A short in CC mode means no smoke | The output capacitor dumps first: 0.45 J for 1000 µF at 30 V. USB ports are not unlimited sources either | Calculation | Misleading | Fixed |
| 2026-12-28 | *Bench Power Supply* | Combine channels in series for more voltage | Omits that two 60 V channels make 120 V DC, a shock hazard | Calculation | Misleading | Fixed |

### Debugging, Failure & Repair Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Bench Tooling* | Remove conformal coating by burning through it with an iron | Hot work on polyurethane gives off isocyanates, which cause asthma. The page only says "produces fumes" | [HSE MR6](https://www.hse.gov.uk/pubns/guidance/mr6.pdf), written for painted metal; the chemistry is the same | Unsafe | Fixed |
| 2026-12-28 | *Bench Tooling* | A wrist strap "must be connected to ground" | Omits the 1 MΩ resistor in the cord, and that a strap must not be worn around exposed circuits of 250 V or more. A strap wired straight to ground makes a shock worse | [ESD Association, Part 3](https://www.esda.org/esd-overview/esd-fundamentals/part-3-basic-esd-control-procedures-and-materials/) | Unsafe | Fixed |
| 2026-12-28 | *Bench Tooling* | Clean with IPA, aerosol flux remover and contact cleaner | Never says that they are flammable. IPA flashes at 12 °C, below room temperature, and it is used next to a hot iron | [PubChem, flash point](https://pubchem.ncbi.nlm.nih.gov/compound/3776) | Unsafe | Fixed |
| 2026-12-28 | *Bench Tooling* | Rosin fume is irritating; a carbon-filter fan is enough | Rosin fume is a top cause of occupational asthma. Bench boxes are of limited use without a HEPA filter | [HSE](https://www.hse.gov.uk/asthma/solderers.htm) | Misleading | Fixed |
| 2026-12-28 | *Bench Tooling* | Power semiconductors are robust against ESD | Power MOSFETs are rated 100–2,000 V, the same range as CMOS. The next sentence of the page says so too | [onsemi AND9059](https://onsemi.com/pub/Collateral/AND9059-D.PDF) | Wrong | Fixed |
| 2026-12-28 | *Bench Tooling* | Pink poly bags protect parts in storage and transit | They only avoid making charge. Outside a protected area the package must also shield against discharge | [ESD Association, Part 3](https://www.esda.org/esd-overview/esd-fundamentals/part-3-basic-esd-control-procedures-and-materials/) | Misleading | Fixed |
| 2026-12-28 | *Bench Tooling* | Do not mix: lead-free joints reworked with leaded solder are unreliable | Depends on how much lead ends up in the joint. 2–5% can shorten fatigue life, but the mix is probably no worse than tin-lead | [SMT007](https://iconnect007.com/article/48909/reworking-leadfree-solder-in-pcb-assembly/48912/smt) | Misleading | Fixed |
| 2026-12-28 | *Bench Tooling* | Ceramic tweezers are for working near live circuits | They are not rated insulated tools. Fine for low voltage only | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Bench Tooling* | Temperature-controlled stations hold their setpoint whatever the load | Only within their power. The next row says a 25 W iron cannot | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Field Failure Modes* | Brown residue by a capacitor: "it's leaking" | Tan or brown glue used to hold large capacitors looks the same. Check before condemning the part | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Common Failure Modes* | Electrolytic ESR is worse when hot | The reverse. ESR falls as it warms, so a worn capacitor fails on a cold start and recovers | [Nichicon technical notes](https://www.nichicon.co.jp/english/products/pdf/aluminum.pdf), Fig. 1-11 | Wrong | Fixed |
| 2026-12-28 | *Common Failure Modes* | Feel for hot components; touch test | No condition. In mains equipment, heatsinks and cores can be live. Also on *Diagnosing Magnetics* | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Fault Isolation* | A bad signal at the midpoint means a fault in the first half | The second half may be loading it down, and inside a feedback loop every node looks wrong | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Fault Isolation* | Tie an input high or low | If something still drives that node, the two outputs fight and one can be damaged | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Fault Isolation* | Force a rail with a bench supply | Omits disconnecting the board's own regulator, which can be back-fed, and setting a current limit | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Fault Isolation* | Probe the crystal with a scope; no clock means nothing works | An ordinary probe can stop the crystal, and many chips run from an internal oscillator. Already right on *Clock Frequency* | [ST AN2867](https://www.st.com/resource/en/application_note/an2867-guidelines-for-oscillator-design-on-stm8afals-and-stm32-mcusmpus-stmicroelectronics.pdf): probe of 1 pF or less | Misleading | Fixed |
| 2026-12-28 | *Fault Isolation* | A continuity beep confirms the connection | Low-value resistors, inductors and core rails beep too. The page also never says to remove power first | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Fault Isolation* | SOT-23-5 and SOT-223 are 3-terminal devices | Five and four terminals | Package drawings | Imprecise | Fixed |
| 2026-12-28 | *Post-Mortems* | An AMS1117 needs 0.1–0.5 Ω of output capacitor ESR | The datasheet gives no such range. The owner confirmed that the example is invented, so it now uses an LM1117, which needs at least 10 µF and 0.3–22 Ω | [TI LM1117](https://www.ti.com/lit/ds/symlink/lm1117.pdf) | Wrong | Fixed |
| 2026-12-28 | *Post-Mortems* | A bad output capacitor "always" shows as a low voltage | Oscillation can also read high, or look normal on a DMM | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Rework & Repair* | Starts desoldering without removing power | Omits disconnecting mains and batteries, and discharging capacitors | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Rework & Repair* | Glue a lifted pad with super glue, then solder it | Loctite 401 keeps about a third of its strength at 140 °C, and soldering is far hotter. The accepted repair uses epoxy or a dry film adhesive. Said twice | [Loctite 401](https://datasheets.tdx.henkel.com/LOCTITE-401-en_GL.pdf); [IPC-7721 methods](https://iconnect007.com/article/110151/pcb-pad-repair-techniques/110154/smt) | Wrong | Fixed |
| 2026-12-28 | *Triage & First Response* | Touch components "power off first!" | Switched off is not discharged. Mains capacitors hold their charge after unplugging | *Can I Probe Safely* | Unsafe | Fixed |
| 2026-12-28 | *Verification After Repair* | First power-up from a current-limited bench supply | Does not apply to mains equipment, and the page offers nothing in its place. A limit just above normal draw can also stop a switching supply starting | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Verification After Repair* | Device checklists are in "the sub-pages below" | There are none | The page itself | Imprecise | Fixed |
| 2026-12-28 | *Diagnosing Magnetics* | Measure a sense resistor with a scope referenced to one side | The clip earths that node. On an inductor it can short the output or switch node, and on a mains converter it is explosive | *Oscilloscope* | Unsafe | Fixed |
| 2026-12-28 | *Diagnosing Magnetics* | Touch test: too hot to touch above 60 °C | In a mains supply the core and heatsink can be live | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Diagnosing Magnetics* | In a half or full bridge, shoot-through short-circuits the transformer | The current goes straight through the two switches and bypasses the transformer. Only push-pull shorts the winding | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Diagnosing Magnetics* | A sense resistor shows current "with full bandwidth" | Inductance takes over: 10 mΩ with 1 nH above 1.6 MHz | Calculation | Wrong | Fixed |
| 2026-12-28 | *Diagnosing Magnetics* | Hotter at higher frequency, same voltage: the core material is wrong | At a fixed voltage flux falls as frequency rises, so core loss usually falls too. Suspect the winding's AC resistance first | Calculation from the slopes in [TDK N87](https://www.tdk-electronics.tdk.com/download/528882/71e02c7b9384de1331b3f625ce4b2123/pdf-n87.pdf) | Misleading | Fixed |
| 2026-12-28 | *Diagnosing Magnetics* | Core losses rise with temperature, so they run away | Power ferrite loss falls until about 100 °C and rises only beyond. Copper loss rises throughout | [TDK N87](https://www.tdk-electronics.tdk.com/download/528882/71e02c7b9384de1331b3f625ce4b2123/pdf-n87.pdf) | Misleading | Fixed |
| 2026-12-28 | *Diagnosing Magnetics* | One side of the core hotter means DC bias in a push-pull | The same flux passes through the whole path. DC bias heats one switch more, not one side of the core | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Diagnosing Magnetics* | With a saturated inductor, the IC's current limit has not been reached | Saturation causes current spikes, which usually trip the peak limit early. That is why it drops out | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Diagnosing Magnetics* | Ringing that will not damp means too little snubber resistance | The resistor has to match the ringing impedance, and the capacitor has to be big enough. More is not better | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Tools & Fixtures* | A ¼ W or ½ W series resistor is fine for first power-up | Into a short, 47 Ω at 5 V burns 0.53 W, 47 Ω at 12 V 3 W, and 10 Ω at 12 V 14 W | Calculation | Unsafe | Fixed |
| 2026-12-28 | *Tools & Fixtures* | A dim bulb absorbs the fault current instead of the circuit | It limits current but gives no protection from shock. Already on *Dim Bulb Tester* | *Dim Bulb Tester* | Misleading | Fixed |
| 2026-12-28 | *Tools & Fixtures* | Lists one fixture page | There are twelve | The folder | Imprecise | Fixed |
| 2026-12-28 | *Adjustable Load Bank* | Discharge a battery into a home-made MOSFET load | No fuse, no low-voltage cutoff, no polarity check. A failed MOSFET usually shorts, and then so is the battery | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Adjustable Load Bank* | Use an IRFZ44 or IRFP150 as a linear load | Switching MOSFETs can form hot spots and fail in linear mode well inside their power rating | [Nexperia MOSFET handbook](https://mouser.com/pdfdocs/Nexperia_MOSFET_Handbook.pdf), thermal runaway in linear mode | Misleading | Fixed |
| 2026-12-28 | *Adjustable Load Bank* | 1, 1.5 and 3 A resistors give a 0.5 A step, with some non-linearity | No combination gives 0.5 A, and at a fixed voltage the currents add exactly | Calculation | Wrong | Fixed |
| 2026-12-28 | *Adjustable Load Bank* | Resistor loads cannot do fast transients | A resistor switched by a MOSFET is one of the fastest load steps there is. Hand switches bounce | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Breakout & Adapter Cables* | Use BNC-to-clip and BNC-to-banana leads on any circuit | The black lead is the scope's earth. On a mains-connected circuit it is a short | *Oscilloscope* | Unsafe | Fixed |
| 2026-12-28 | *Breakout & Adapter Cables* | Bare clips, grabbers and banana plugs, with no voltage limit | Exposed metal is for low voltage. Mains work needs shrouded leads with a CAT rating | *Is My Instrument Rated* | Misleading | Fixed |
| 2026-12-28 | *Breakout & Adapter Cables* | Extend the scope ground lead to reach further | Adds ringing. The same section goes on to say so | *Ground Connection* | Misleading | Fixed |
| 2026-12-28 | *Amplifier Dummy Load* | 100 W into 4 Ω per channel bridges to 400 W into 8 Ω | 200 W into 8 Ω. 400 W needs 4 Ω, and then each channel drives 2 Ω | Calculation | Wrong | Fixed |
| 2026-12-28 | *Amplifier Dummy Load* | Connect a scope across the load | On a bridged output neither side is ground, and the clip shorts half the output stage | *THD & Noise Floor* | Misleading | Fixed |
| 2026-12-28 | *Amplifier Dummy Load* | A resistor suits any amplifier | Filterless Class D relies on the speaker's inductance, and its output needs a filter before the meter | [TI SLOA068](https://www.ti.com/lit/an/sloa068/sloa068.pdf) | Misleading | Fixed |
| 2026-12-28 | *Amplifier Dummy Load* | A 55 W bulb is a 2–3 Ω load for quick tests | Cold, it is about a tenth of that, near 0.3 Ω, which can trip or damage an amplifier | Calculation | Misleading | Fixed |
| 2026-12-28 | *Capacitor Substitution Box* | A 4-decade box covers 10 pF to 11.11 µF in 10 pF steps | That takes six decades. Four stop at about 0.1 µF | Calculation | Wrong | Fixed |
| 2026-12-28 | *Capacitor Substitution Box* | Connect the box in parallel with the lifted lead and the trace | It goes in place of the capacitor, across the two points it connected | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Capacitor Substitution Box* | Change values while the circuit runs | The box keeps its charge, and switching a new capacitor onto a live node causes a surge | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Current Shunt Fixture* | Avoid the ground problem by measuring on the high side | With an earthed scope this shorts the supply rail to earth. Only a differential probe or isolated input helps | *Oscilloscope* | Unsafe | Fixed |
| 2026-12-28 | *Current Shunt Fixture* | A shunt has no bandwidth limit | Its inductance is the limit: 5 nH exceeds 100 mΩ above 3.2 MHz and 10 mΩ above 320 kHz. Said twice, and contradicted under Limitations | Calculation | Wrong | Fixed |
| 2026-12-28 | *Current Shunt Fixture* | A shunt is non-intrusive and does not break the circuit | It goes in series, so the circuit must be opened. A clamp meter is the one that does not | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Decade Resistance Box* | Rotate through values to stand in for a pot | The dials can pass through 0 Ω or go open between steps, which can destroy a biased stage | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Decade Resistance Box* | A decade box can simulate any sensor | 0.1 Ω on a 350 Ω strain gauge is a jump of 143 microstrain. Switch resistance alone can shift a PT100 by 1 °C | Calculation | Misleading | Fixed |
| 2026-12-28 | *Loopback Plugs* | Loopback checks the baud rate generator | Both directions share one clock, so a wrong baud rate still passes | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Loopback Plugs* | If loopback works, the hardware is functional | Shared faults pass: baud rate, swapped TX and RX, weak levels at the far end | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Loopback Plugs* | For audio loopback, join tip to ring | That shorts left to right, or the two halves of a balanced output. Output must go to input | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Signal Injector* | Clip the ground lead to the chassis | On sets without a mains transformer the chassis can be live. The coupling capacitor has no voltage rating either | Glossary, *Hot chassis* | Unsafe | Fixed |
| 2026-12-28 | *Signal Tracer* | Clip the ground lead to circuit ground; blocks DC with a 0.1 µF capacitor | Same two problems, and the page suggests headphones | Glossary, *Hot chassis*; *Signal Present* | Unsafe | Fixed |
| 2026-12-28 | *Signal Tracer* | A 1N5817 suits an RF probe | It is a power diode with tens to over 100 pF: about 1 kΩ at 1 MHz, which swamps the circuit | [onsemi 1N5817](https://www.onsemi.com/download/data-sheet/pdf/1n5817-d.pdf), Fig. 10 | Wrong | Fixed |
| 2026-12-28 | *Signal Tracer* | The RF probe traces from the antenna on | A diode detector needs tens of millivolts or more. Antenna and early RF signals are far weaker | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Signal Tracer* | Hears microvolt signals | An LM386 at its maximum gain of 200 turns 100 µV into 0.05 mW | Calculation | Imprecise | Fixed |
| 2026-12-28 | *Signal Tracer* | Start at the output and work back | The table on the same page says input to output. Either works | The page itself | Imprecise | Fixed |

### Fundamentals Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Frequency-Dependent Behavior* | Two 100 nF caps in parallel have half the ESR and ESL, "with the same total capacitance" | They add up to 200 nF. The fair comparison is with one 200 nF part | Calculation | Wrong | Fixed |
| 2026-12-28 | *Frequency-Dependent Behavior* | A 10 µF electrolytic has its minimum at 50 kHz and is fully inductive at 10 MHz | With 10 nH its resonance is near 500 kHz. With 2 Ω of ESR the impedance is flat from about 8 kHz to 30 MHz, so ESR limits it, not inductance | Calculation | Wrong | Fixed |
| 2026-12-28 | *Frequency-Dependent Behavior* | 100 nF in 0805 resonates at 20–30 MHz | That needs 0.3–0.6 nH. With 0.5–1 nH it is 16–23 MHz | Calculation | Imprecise | Fixed |
| 2026-12-28 | *Frequency-Dependent Behavior* | 1 ns edges contain energy into the GHz range | The knee is 350–500 MHz. Beyond it the content falls quickly | Calculation | Imprecise | Fixed |
| 2026-12-28 | *Impedance & Reactance* | A bypass cap that works at 1 kHz is "nearly invisible" at 1 MHz because its impedance fell | Falling impedance is what makes a bypass cap work better. It reads as the opposite | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Resonance & Q* | Q below 1 is overdamped, and Q of 0.5 to 1 is critically damped to underdamped | The two ranges overlap. Overdamped is below 0.5, and critical damping is exactly 0.5 | Calculation | Wrong | Fixed |
| 2026-12-28 | *Resonance & Q* | Quartz crystals have a Q of 100 to 1000+ | 10,000 to over 100,000, as the same page says further down | The page itself | Wrong | Fixed |
| 2026-12-28 | *Resonance & Q* | A small resistor in series with L, "or parallel with a capacitor", damps ringing | A small resistor across the capacitor shorts out the DC. It needs to be near √(L/C), with a blocking capacitor in series | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Resonance & Q* | Crystals run at one resonance or the other, chosen by "series vs. parallel cut" | Most below 30 MHz run between the two, set by the load capacitance. The cut (AT, for example) is something else | [Wikipedia, crystal oscillator](https://en.wikipedia.org/wiki/Crystal_oscillator) | Misleading | Fixed |
| 2026-12-28 | *Node & Loop Analysis* | Exactly 0 V suggests a short to ground; the supply voltage suggests an open to ground | Each has a second cause: an open on the supply side, or a short to the supply. Resistance with power off tells them apart | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Node & Loop Analysis* | Dependent sources add equations but no unknowns | Each adds one of both: the controlling variable and the equation for it | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Series & Parallel* | T and pi networks cannot be reduced by series/parallel | With a source and a load attached, both can. Bridges and bridged-T networks cannot | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Thévenin & Norton* | To find the short-circuit current, "wire the terminals together" | Fine on paper. On a battery or a large supply it can start a fire | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Thévenin & Norton* | Apply a test voltage and divide by the current | Only right with the independent sources turned off first | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Thévenin & Norton* | Matched impedances matter in audio | Modern audio drives a high input from a low output. Matching is for tube output transformers and long telephone lines | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Voltage Dividers & Loading* | Thermal noise sets a "lower limit on bandwidth" | Noise grows with bandwidth, so it sets an upper limit | Calculation | Wrong | Fixed |
| 2026-12-28 | *Voltage Dividers & Loading* | Rule of thumb: "approximately R2 if R2 << R1 isn't true" | Garbled. The output resistance is about R2 when R2 **is** much smaller than R1 | Calculation | Misleading | Fixed |
| 2026-12-28 | *Contactors* | A contactor "is a circuit breaker that can be actuated remotely" | It has no overcurrent protection and may not survive breaking a short. Needs a fuse or breaker upstream | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Contactors* | Direct-on-line: the contactor connects the motor directly to the supply | Omits the overload relay. Without one a stalled motor burns. The page mentions none anywhere | [LM Photonics](https://www.lmphotonics.com/star_delta.htm) | Unsafe | Fixed |
| 2026-12-28 | *Contactors* | Lists welding and open contactors, but no isolation advice | An open contactor is not a safe disconnect: contacts weld, and the coil and auxiliary circuits stay live | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Contactors* | Blowout magnets are used in DC contactors; suggested for batteries and EVs | Many are polarized. Wired backwards they break far less: one is rated 600 A at 450 V forward, 300 A at 200 V reverse | [Panasonic EV relays](https://na.industrial.panasonic.com/products/relays-contactors/contactors/series/2800) | Unsafe | Fixed |
| 2026-12-28 | *Contactors* | Star-delta uses two contactors, and closed transition adds a third | Three: main, star and delta. Closed transition adds a fourth | [LM Photonics](https://www.lmphotonics.com/star_delta.htm) | Wrong | Fixed |
| 2026-12-28 | *Contactors* | Star starting cuts the current to a third | It cuts the torque to a third as well, so a loaded motor may not start | [LM Photonics](https://www.lmphotonics.com/star_delta.htm) | Misleading | Fixed |
| 2026-12-28 | *Reed Switches* | Heads the magnetized-reed problem "Demagnetization" | The opposite: residual magnetism | The page itself | Imprecise | Fixed |
| 2026-12-28 | *Relays* | "Always" put a flyback diode on the coil | On an AC coil the diode shorts every other half-cycle. AC coils need an RC snubber or varistor | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Relays* | Solid-state relays: leakage "can be a problem for low-power loads" | The load side is live while off, which is a shock hazard, and they usually fail shorted. Not a safe disconnect | [Omron SSR notes](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/2577/SSR%20Design%20Considerations.pdf) for the leakage; reasoning for the rest | Unsafe | Fixed |
| 2026-12-28 | *Relays* | Milliohms, "not the tens of milliohms of a power MOSFET" | Many power MOSFETs are below 5 mΩ, and a common relay is specified at up to 100 mΩ | [Omron G5LE](https://www.farnell.com/datasheets/2182434.pdf) for the relay | Wrong | Fixed |
| 2026-12-28 | *Relays* | No minimum current; "the contacts don't care what's flowing through them" | Power contacts need a minimum load to stay clean, often around 100 mA at 5 V | [Omron G5LE](https://www.farnell.com/datasheets/2182434.pdf) | Misleading | Fixed |
| 2026-12-28 | *Relays* | Drop-out is typically 25–50% of nominal | The guaranteed figure is often only 10%, so a coil can hold in on a small leakage | [Omron G5LE](https://www.farnell.com/datasheets/2182434.pdf) | Misleading | Fixed |
| 2026-12-28 | *Relays* | Use slow-blow fuses when switching inductive loads | A fuse does nothing for contact arcing. A snubber or diode at the load does | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Speakers & Buzzers* | The speaker is part of a Class D amplifier's filter | Only in filterless designs with short leads. Above about 10 W an LC filter is needed | [TI SLOA119](https://www.ti.com/lit/an/sloa119b/sloa119b.pdf) | Misleading | Fixed |
| 2026-12-28 | *Speakers & Buzzers* | Switch a speaker between supply and ground with a transistor | Puts DC through it: 3 W in 8 Ω at 5 V if the pin sticks on. Also needs a diode. The page warns about DC elsewhere | Calculation | Misleading | Fixed |
| 2026-12-28 | *Speakers & Buzzers* | A piezo draws microamps at audio frequencies | 20 nF at 4 kHz and 5 V draws 2.5 mA | Calculation | Wrong | Fixed |
| 2026-12-28 | *Speakers & Buzzers* | Electromagnetic buzzers need "just DC" | Only the kind with a built-in oscillator. The plain kind needs a driven signal and a flyback diode | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Conservation of Energy* | Power balance is KVL applied to the whole circuit | It takes KCL as well | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Energy, Fields & Loads* | A "finger check" finds heat faster than measuring | No condition. Mains heatsinks and cores can be live | *Can I Probe Safely* | Unsafe | Fixed |
| 2026-12-28 | *Kirchhoff's Laws* | "Positive term going toward zero" | Has no clear meaning, right where the sign rule is given | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Power Basics* | S² = P² + Q² | Only for sine waves. With rectifiers and switching supplies, harmonics add a third term. The loads page raises this case | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Power Basics* | Real power is what is dissipated as heat | It also does mechanical work, and becomes light or sound | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Sourcing & Sinking* | A sagging HIGH means the source limit has been reached | It sags in proportion to current from the first milliamp. The limit is where the level leaves its guaranteed range | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Sourcing & Sinking* | Connects an LED from a pin to ground, and from supply to pin | No series resistor is mentioned anywhere on the page | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Thermal Reality* | A ¼ W resistor is rated at 25 °C | Usually 70 °C. Also on *Resistors* | [Vishay CRCW](https://www.vishay.com/docs/20035/dcrcwe3.pdf) | Wrong | Fixed |
| 2026-12-28 | *Thermal Reality* | At 100 °C it can handle about 100 mW | 160 mW, on the page's own derating line from 70 to 155 °C | Calculation | Wrong | Fixed |
| 2026-12-28 | *Thermal Reality* | Thermal ratings often assume some airflow | The usual junction-to-ambient figure is measured in still air, on a standard test board that is often better than the real one | [TI SPRA953](https://ti.com/lit/SPRA953) | Wrong | Fixed |
| 2026-12-28 | *Thermal Reality* | Judge temperature by touch, and by what burns "immediately on contact" | No warning about live parts, and it describes a burn as a test | *Can I Probe Safely* | Unsafe | Fixed |
| 2026-12-28 | *Thermal Reality* | Electrolytic life halves for every 10 °C above the rated temperature | Reads as if running above the rating were allowed. The rule works downward: life doubles for every 10 °C below | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Audible Noise* | Press on parts with a wooden stick or a plastic pen | This is on running chargers and LED drivers, whose parts are at mains voltage | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Audible Noise* | Amorphous and nanocrystalline metals have very low magnetostriction | Iron-based amorphous, the transformer kind, is about 27 ppm, higher than silicon steel. Only cobalt-based and nanocrystalline are near zero | [Metglas](https://metglas.com/magnetic-materials/) | Wrong | Fixed |
| 2026-12-28 | *Audible Noise* | An overloaded transformer hums louder because the core is pushed harder | Core flux is set by voltage and frequency, and falls slightly under load. The extra noise is from the windings | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Inrush Current* | The first peak reaches remanence plus normal flux, 1.6–1.8× | Starting at a zero crossing adds twice the normal peak: 2.6–2.8×. Integrated over one cycle to check | Calculation | Wrong | Fixed |
| 2026-12-28 | *Inrush Current* | An inductor ramping to 3 A through 4 Ω can briefly go past its final current | A plain RL circuit never overshoots. That takes a capacitor | Calculation | Wrong | Fixed |
| 2026-12-28 | *Inrush Current* | Switching at the voltage peak avoids adding to the remanence | The residual flux still offsets it: 1.7× instead of 2.7× | Calculation | Misleading | Fixed |
| 2026-12-28 | *Inrush Current* | An NTC "takes seconds to cool down" | 30 seconds to two minutes. It also runs very hot in normal use, which the page omits | [TDK](https://www.tdk-electronics.tdk.com/download/2982800/f5be4fca9d1f66204de9cf37891e5265/ntc-thermistors-icl-an.pdf) | Misleading | Fixed |
| 2026-12-28 | *Inrush Current* | 2 A equipment may need a 3 A or 5 A slow-blow fuse | True for a designer. Someone repairing must fit only the marked type and rating | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Leakage & Ringing* | k = 0.99 on 1 mH gives 10 µH of leakage | Per winding. Measured with the secondary shorted, which is what the switch sees, it is about 20 µH | Calculation | Imprecise | Fixed |
| 2026-12-28 | *Leakage & Ringing* | Leakage inductance varies with DC bias | It is mostly in air, so bias barely changes it | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Saturation* | Laminated steel saturates at 1.0–1.5 T | 1.6–2.2 T for transformer steel | [Wikipedia, saturation](https://en.wikipedia.org/wiki/Saturation_(magnetic)) | Wrong | Fixed |
| 2026-12-29 | *Saturation* | A core stores energy by aligning its domains | In a gapped core, most of the energy is in the gap, as *Selection Guide* says | Calculation: 93% in a 0.5 mm gap | Misleading | Fixed |
| 2026-12-29 | *Saturation* | Saturation depends on current | True for inductors. Volts and time set a transformer's flux, and load current does not | Transformer EMF equation, as on *Transformers* | Misleading | Fixed |
| 2026-12-28 | *Selection Guide* | Worst case is maximum input for a boost, minimum input for a buck | Backwards. At 5 V out, a buck's ripple grows from 0.6 A at 8 V to 1.1 A at 16 V. A boost's inductor current is highest at minimum input | Calculation | Wrong | Fixed |
| 2026-12-28 | *Selection Guide* | A common-mode choke can saturate from the DC load current | The two windings cancel it. Only imbalance and common-mode current magnetize the core. *Common-Mode vs Differential-Mode* has it right | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Selection Guide* | "20 Hz into 8 Ω reflected" needs several henries | 8 Ω needs 64 mH. A 5 kΩ tube load needs about 40 H | Calculation | Wrong | Fixed |
| 2026-12-28 | *Selection Guide* | Audio output transformers have a low turns count | Tens of henries takes thousands of primary turns, with a DC resistance of tens to hundreds of ohms | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Selection Guide* | AC resistance matters little in a flyback | Both windings carry pulses, not smooth DC, so it matters a lot | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Winding & Core Losses* | Ferrite resistivity is 10⁴–10⁶ Ω·cm | That is nickel-zinc. Manganese-zinc power ferrite is hundreds to thousands; N87 is 1,000 | [TDK N87](https://www.tdk-electronics.tdk.com/download/528882/71e02c7b9384de1331b3f625ce4b2123/pdf-n87.pdf), [Fair-Rite](https://fair-rite.com/soft-magnetic-ferrites-101/) | Wrong | Fixed |
| 2026-12-28 | *Winding & Core Losses* | Hotter at higher frequency, at constant current, means core loss | Winding AC resistance rises too, and in a converter the ripple and core flux fall. Same error as on *Diagnosing Magnetics* | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Winding & Core Losses* | Eddy currents dominate in nickel-zinc ferrite | Its resistivity is far too high. Other (residual) losses take over | [Fair-Rite](https://fair-rite.com/soft-magnetic-ferrites-101/), resistivity; reasoning | Wrong | Fixed |
| 2026-12-28 | *Winding & Core Losses* | Loss curves are measured at 25 °C | Power ferrite datasheets lead with 100 °C | [TDK N87](https://www.tdk-electronics.tdk.com/download/528882/71e02c7b9384de1331b3f625ce4b2123/pdf-n87.pdf) | Imprecise | Fixed |
| 2026-12-28 | *Capacitors* | Two capacitors in series double the voltage, "useful for AC mains work" | Parts across the mains must be approved safety types (X or Y). Two ordinary ones are no substitute | [Vishay 28153](https://www.vishay.com/docs/28153/acfilmconnectionmains.pdf) | Unsafe | Fixed |
| 2026-12-28 | *Capacitors* | Covers energy storage with no word about stored charge | Large and high-voltage capacitors stay dangerous after power is off, and can partly recharge themselves | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Capacitors* | Identical capacitors in series share voltage equally | At DC, leakage sets the split, and that varies even between identical parts. They need balancing resistors | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Resistors* | No mention of a maximum working voltage | An 0805 is limited to 150 V whatever its power. On mains it can arc over | [Vishay CRCW](https://www.vishay.com/docs/20035/dcrcwe3.pdf) | Unsafe | Fixed |
| 2026-12-28 | *Resistors* | Paralleled resistors with positive tempco run away | They balance: the hotter one rises in value and takes less. Negative tempco is what runs away | Calculation | Wrong | Fixed |
| 2026-12-28 | *Resistors* | Tolerances add in series | In ohms they do, in percent they don't: two 5% parts in series are still 5% | Calculation | Wrong | Fixed |
| 2026-12-28 | *Resistors* | Drifting resistance readings "on a powered circuit" | Resistance cannot be measured with power on. *Measurement Basics* says so | *Measurement Basics* | Wrong | Fixed |
| 2026-12-28 | *Transformers* | Output too high from a CT: "check the burden resistor immediately" | Sends the reader to a terminal that may be at kilovolts. The primary must be off first | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Transformers* | A 1500 V rating withstands that voltage between windings | It is a test, usually for 60 seconds. For 1500 V the working voltage is about 220–250 V | [Coilcraft](https://www.coilcraft.com/getmedia/0a2a7ef0-3fd8-4823-a32e-92df227208b9/Doc1226_Hipot_Testing.pdf) | Unsafe | Fixed |
| 2026-12-28 | *Transformers* | Isolation is a property of transformers: "no DC path" | Not autotransformers, including variacs, which share one winding | *Variac* | Unsafe | Fixed |
| 2026-12-28 | *Transformers* | Leakage is why flyback transformers have a gapped core | The gap is there to store energy. It does not reduce leakage | Reasoning | Misleading | Fixed |
| 2026-12-28 | *BJTs* | V_CE stuck at 0.1–0.3 V: check if the load draws more than the bias allows | That pulls it **out** of saturation and V_CE rises. Low V_CE means more base drive than the load needs | Reasoning | Wrong | Fixed |
| 2026-12-28 | *MOSFETs* | Most modern MOSFETs have protection diodes | CMOS inputs and some small MOSFETs do. Most discrete power MOSFETs have a bare gate, and the ±20 V limit goes unmentioned | Reasoning; ESD range in [onsemi AND9059](https://onsemi.com/pub/Collateral/AND9059-D.PDF) | Wrong | Fixed |
| 2026-12-28 | *MOSFETs* | Choose a gate voltage well above threshold | Threshold is where it barely conducts. The figure to use is the gate voltage at which on-resistance is specified | [TI CSD17313Q2](https://www.ti.com/lit/ds/symlink/csd17313q2.pdf), specified at 3, 4.5 and 8 V | Misleading | Fixed |
| 2026-12-28 | *MOSFETs* | Ringing means high gate impedance; cure it with a gate resistor or a stronger driver | Those are opposites. Ringing comes from too little resistance, slow edges from too much | Reasoning | Misleading | Fixed |
| 2026-12-28 | *MOSFETs* | As an analog switch, gate low is an open circuit | The body diode still conducts one way. Blocking both ways takes two back to back | Reasoning | Misleading | Fixed |
| 2026-12-28 | *MOSFETs* | The same device suits switching and linear use | Modern switching MOSFETs can form hot spots in linear mode well inside their power rating | [Nexperia MOSFET handbook](https://mouser.com/pdfdocs/Nexperia_MOSFET_Handbook.pdf) | Misleading | Fixed |
| 2026-12-28 | *Protection & Clamping* | GDT for AC mains | Across the line it keeps conducting mains current after the surge and burns. It needs a varistor in series | [GDTs in power circuits](https://mouser.com/pdfDocs/ApplicationofGasDischargeTubesinPowerCircuits_en.pdf) | Unsafe | Fixed |
| 2026-12-28 | *Protection & Clamping* | A MOV as the primary mains protector | A worn one overheats and can catch fire. Needs a fuse and a thermal cutout | [IAEI](https://iaeimagazine.org/2004/march2004/metal-oxide-varistor-degradation/) | Unsafe | Fixed |
| 2026-12-28 | *Protection & Clamping* | MOV clamping voltage creeps **upward** | The varistor voltage falls and leakage rises, which is what overheats it | [IAEI](https://iaeimagazine.org/2004/march2004/metal-oxide-varistor-degradation/) | Wrong | Fixed |
| 2026-12-28 | *Protection & Clamping* | GDTs have a high arc voltage, 60–90 V | The arc is 10–30 V. The higher figure is the glow stage before it | [GDTs in power circuits](https://mouser.com/pdfDocs/ApplicationofGasDischargeTubesinPowerCircuits_en.pdf), [CP Clare](https://hallaweb.jlab.org/tech/Detectors/public_html/manuals/data_sheets-manuals/A-C/C/cp_clare/SP_APNOT.PDF) | Wrong | Fixed |
| 2026-12-28 | *Protection & Clamping* | A TVS that fails open was worn out by small surges | It normally fails short. Open means a very large pulse, or a short that then burned out | [Vishay, TVS failure modes](https://www.vishay.com/docs/88440/failurem.pdf) | Wrong | Fixed |
| 2026-12-28 | *Protection & Clamping* | Relay energy is lost in the flyback diode | Mostly in the coil's own resistance: the diode drops 0.7 V against about 12 V | Calculation | Misleading | Fixed |
| 2026-12-28 | *Thyristors* | A mains power control page with no warning | An off triac leaks and is not a disconnect, the whole control circuit is at mains voltage, and the metal tab is live unless the part is an insulated type | [ST BTA16](https://www.st.com/resource/en/datasheet/bta16.pdf) | Unsafe | Fixed |
| 2026-12-28 | *Thyristors* | Snubber: 100 Ω and 100 nF across the triac | Does not say that the capacitor must be mains-rated (X2) and the resistor pulse-rated. It also passes about 5 mA at 120 V while off | Calculation; [Vishay 28153](https://www.vishay.com/docs/28153/acfilmconnectionmains.pdf) | Unsafe | Fixed |
| 2026-12-28 | *Thyristors* | 100 Ω to 1 kΩ from gate to cathode on sensitive-gate SCRs | 100 Ω takes 7 mA, and these trigger at 200 µA or less. 1 kΩ is the usual value | [ST X02](https://www.st.com/resource/en/datasheet/x02.pdf) | Misleading | Fixed |
| 2026-12-28 | *Balanced vs Unbalanced* | Balanced means equal and opposite voltages | Balanced means equal impedance to ground. The next page and the glossary say so | *Single-Ended vs Differential* | Misleading | Fixed |
| 2026-12-28 | *Balanced vs Unbalanced* | An unbalanced source into a balanced input drops CMRR to near zero | Only if the cold leg is grounded at the receiver. Run to the source's ground, much of the rejection remains | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Balanced vs Unbalanced* | Audio grounds the shield at one end | AES48 bonds it to the chassis at both ends. One end is a workaround for equipment wired wrongly inside | [Rane Note 110](https://www.ranecommercial.com/legacy/note110.html), [Rane Note 151](https://ranecommercial.com/legacy/note151.html) | Misleading | Fixed |
| 2026-12-28 | *Balanced vs Unbalanced* | A transformer balun isolates | Only with separate windings. Many RF baluns are transmission-line or autotransformer types | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Common-Mode vs Differential-Mode* | "Connecting a scope probe between the two conductors" of a pair | An ordinary probe's clip is earth, so it shorts one conductor | *Oscilloscope* | Unsafe | Fixed |
| 2026-12-28 | *Common-Mode vs Differential-Mode* | Filter with Y-capacitors to ground and an X-capacitor across the line | On mains these are approved safety parts, and the Y type needs a working earth | [Vishay 28153](https://www.vishay.com/docs/28153/acfilmconnectionmains.pdf) | Unsafe | Fixed |
| 2026-12-28 | *Common-Mode vs Differential-Mode* | Conversion = V_cm × (Z₁−Z₂)/(Z₁+Z₂) | Ignores the receiver. For 300 and 310 Ω into 20 kΩ it gives −36 dB; the real figure is −66 dB | Calculation | Wrong | Fixed |
| 2026-12-28 | *Common-Mode vs Differential-Mode* | 100 dB at DC, 60 dB at 1 kHz, 40 dB at 100 kHz | Does not follow the 20 dB per decade in the sentence before, or the table below | Calculation | Imprecise | Fixed |
| 2026-12-28 | *Common-Mode vs Differential-Mode* | If a ferrite does nothing, the noise is differential | It may also have too little impedance at that frequency, or be in the wrong place | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Single-Ended vs Differential* | A ±200 mV differential signal swings each conductor 200 mV from its middle | 100 mV. The page's own definition, A minus B, gives that | Calculation | Wrong | Fixed |
| 2026-12-28 | *Single-Ended vs Differential* | Scope math has poor CMRR because the channels share a ground | The cause is that the channels and probes are not matched in gain | Search results for LeCroy and Tektronix; pages would not open. Reasoning | Wrong | Fixed |
| 2026-12-28 | *Single-Ended vs Differential* | Shielding gets worse with frequency because of skin depth | Skin depth makes a solid shield better. Openings and connections make it worse | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Go & Return Paths* | Never split the ground plane | One exception is missing: a mains isolation barrier must have no copper across it | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Go & Return Paths* | Radiation and pickup both scale with area and frequency squared | Radiated field does. Induced pickup scales with area and frequency | Calculation | Misleading | Fixed |
| 2026-12-28 | *Reference Planes & Grounds* | A scope on batteries or "with an isolation adapter" has no constraint | Its metal parts and every clip rise to whatever the clip touches. Only insulated, rated inputs are safe. Said twice | *Isolation or Differential* | Unsafe | Fixed |
| 2026-12-28 | *Reference Planes & Grounds* | Use "isolation transformers" for noise | Means signal transformers. A mains one that lifts the earth is the very thing the bullet warns against | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Reference Planes & Grounds* | Draws chassis ground as three equal lines | That is not a standard symbol. Chassis is one line with slanted strokes | [IEEE 315 symbols, on Wikipedia](https://en.wikipedia.org/wiki/Ground_(electricity)) | Wrong | Fixed |
| 2026-12-28 | *Measurement Basics* | A 4.5-digit meter resolves 10 µV on a 1 V range | It counts to 19,999, so 1.9999 V: 100 µV | Calculation | Wrong | Fixed |
| 2026-12-28 | *Notation & Schematics* | Chassis: like earth "with a line under". Signal: triangle or "three shorter lines" | Chassis is a line with slanted strokes, signal a hollow triangle | [IEEE 315 symbols, on Wikipedia](https://en.wikipedia.org/wiki/Ground_(electricity)) | Wrong | Fixed |
| 2026-12-28 | *SI Units & Prefixes* | Some schematics use "M" for milli | The live trap is SPICE, where 1M is one **milli**ohm and mega is "Meg". On old capacitors "MF" means microfarad | [ngspice manual](https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml) | Misleading | Fixed |

### Analog Electronics Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Multistage Amplifiers* | Loading is "why impedance matching between stages matters" | The aim is the opposite: low output into high input impedance, as the fixes listed next say | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Op-Amps* | Most op-amps are not stable with capacitive loads | Most tolerate some, often about 100 pF at unity gain. The limit is in the datasheet | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Op-Amps* | Lists the comparator among linear functions, and an op-amp as a poor comparator | A comparator is not linear. Also missing: many op-amps have clamp diodes between the inputs, which conduct when used that way | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Single-Transistor Amplifiers* | Distortion only at low signal levels means bias near cutoff | A single stage near cutoff gets worse as the signal grows. Distortion that is worst at low level is crossover distortion | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Single-Transistor Amplifiers* | A coupling cutoff 10× below the signal avoids tilt | It keeps phase shift to 6°, but a square wave still droops 27%. For under about 3%, 100× | Calculated | Misleading | Fixed |
| 2026-12-28 | *DC Biasing* | Overdrive from 0.5 to 1.5 V is a 3:1 variation in I_D | Saturation current goes with the square of overdrive: 9:1 | Calculated | Wrong | Fixed |
| 2026-12-28 | *DC Biasing* | BJT noise is lowest from hundreds of µA to a few mA | It depends on source resistance. The best current is about 370 µA for 1 kΩ, 37 µA for 10 kΩ, 4 µA for 100 kΩ (β = 200) | Calculated | Misleading | Fixed |
| 2026-12-28 | *Operating Regions* | Saturation gives a flat top, cutoff a flat bottom. Said four times | Reversed for the common-emitter stage described: saturation pulls the collector low, cutoff leaves it at VCC. The page itself says so under *Cutoff* | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Operating Regions* | A heavier load can push a transistor into saturation | As a switch, it pulls the transistor **out** of saturation, and it overheats | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Operating Regions* | Gain is highest mid-swing and lower near both extremes | In a BJT stage without degeneration, gain rises with collector current, so it is lowest near cutoff and rises until saturation begins | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Temperature & Drift* | R_DS(on) tempco makes paralleled MOSFETs share current | Only when fully on. In linear use the falling threshold makes the hottest one take more | Reasoning; see *MOSFETs* | Misleading | Fixed |
| 2026-12-28 | *Active Filters* | Op-amp offset is naturally blocked in high-pass and band-pass filters | They block DC from the stage before. The op-amp adds its own offset at the output | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Active Filters* | GBW of 10× cutoff, "more for high-Q" | Fine for Butterworth (cutoff 2% off). At Q = 5 it moves the peak and leaves the gain at cutoff 14 dB low; 100× leaves it 1 dB low | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Active Filters* | Above its bandwidth, a filter "deviates" | A Sallen-Key low-pass stops attenuating and lets high frequencies through, because op-amp output impedance rises. A final RC fixes it | [TI SLOA049D](https://www.ti.com/lit/an/sloa049d/sloa049d.pdf), section 11.1 | Misleading | Fixed |
| 2026-12-28 | *RC & RL Filters* | 1 µF is the standard choice for 20 Hz into 10 kΩ | That puts 20 Hz itself 2.1 dB down. 4.7 µF gives 0.1 dB | Calculated | Misleading | Fixed |
| 2026-12-28 | *RC & RL Filters* | A cutoff one decade below the signal minimizes tilt | Same as on *Single-Transistor Amplifiers*: 27% droop on a square wave | Calculated | Misleading | Fixed |
| 2026-12-28 | *RC & RL Filters* | For precision, switch to active filters | Their cutoff is set by the same resistors and capacitors. Tolerance is no better | Reasoning | Wrong | Fixed |
| 2026-12-28 | *RC & RL Filters* | Two RC stages put the −3 dB point at 0.64 × f_c | Only with a buffer between. Two equal stages connected directly give 0.37 | Calculated | Imprecise | Fixed |
| 2026-12-28 | *RC & RL Filters* | A high-pass is used for tilt correction | A high-pass is what causes tilt | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Feedback & Loop Intuition* | Feedback lowers output impedance | Only when it senses voltage. Sensing current raises it, as in a current source | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Feedback & Loop Intuition* | The ringing frequency shows "where phase margin is worst". Also on *Stability & Oscillation*, twice | Phase margin is defined at one frequency, the crossover. Ringing happens near it | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Layout & Parasitics* | A 10 mil trace in 1 oz copper is about 1 Ω per inch | About 50 mΩ per inch, 20 times less. *Thermal Considerations* already has it right | Calculated | Wrong | Fixed |
| 2026-12-28 | *Layout & Parasitics* | Use a solid, unbroken ground plane | The exception is missing: no copper may cross a mains isolation barrier | Same as *Go & Return Paths* | Unsafe | Fixed |
| 2026-12-28 | *Noise Sources* | Use low-value resistors at high-impedance nodes | Right for resistors in series with the signal. A bias or photodiode feedback resistor should be **large**: its noise current falls as it grows | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Noise Sources* | Noise measurement needs averaging | Averaging scope traces removes the noise being measured. RMS over many samples, or averaged spectra, is what is meant | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Noise Sources* | Lists resistors among active devices, all with 1/f noise | Resistors are passive, and only show it with DC across them | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Stability & Oscillation* | Squeeze the feedback resistor between two fingers | No voltage limit given. In an offline supply or a tube amplifier that is a shock | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Stability & Oscillation* | Unity gain has the **highest** noise gain | The lowest, 1. That gives the most loop gain and bandwidth, which is why it is the worst case | [TI SBOA081](https://www.ti.com/lit/an/sboa081/sboa081.pdf) | Wrong | Fixed |
| 2026-12-28 | *Stability & Oscillation* | At the same gain, non-inverting has higher noise gain than inverting | Lower: G against G + 1. That is why it is the less stable of the two | Calculated | Wrong | Fixed |
| 2026-12-28 | *Stability & Oscillation* | Try 10–100 pF across the feedback resistor | Makes a current-feedback amplifier oscillate. "Stable at unity, stable everywhere" also needs a resistive feedback network | [TI SLVA051](https://www.ti.com/lit/an/slva051/slva051.pdf) | Misleading | Fixed |
| 2026-12-28 | *Decoupling & Bypassing* | Anti-resonance is rare in practice | It is common with low-ESR ceramics of mixed values. Other pages in the notebook say so | Reasoning; *Decoupling at RF* | Misleading | Fixed |
| 2026-12-28 | *Decoupling & Bypassing* | A ferrite bead and capacitor make a low-pass filter | Undamped, they can resonate and amplify noise, and the bead loses impedance under DC current | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Reference Voltages* | A buffer eliminates load regulation error | It adds its own offset and drift, which can exceed the error removed | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Switching Regulators* | The loop to keep tight runs through the inductor. Said twice | The critical loop is input capacitor, switch, diode, and back. The inductor is not in it. In a boost it is switch, diode, output capacitor | [Rohm, converter PCB layout](https://fscdn.rohm.com/en/products/databook/applinote/ic/power/switching_regulator/converter_pcb_layout_appli-e.pdf) | Wrong | Fixed |
| 2026-12-28 | *Switching Regulators* | Boost section has no mention of short circuits | Most have a direct path from input to output through the inductor and diode: turning the converter off does not turn the output off, and it cannot stop a short | [TI TPS61023](https://www.ti.com/lit/ds/symlink/tps61023.pdf) lists true disconnection as a special feature; Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Switching Regulators* | 12 V to 3.3 V at 1 A: 0.5–1.5 W lost at 85–95%, 6–17× less heat | 0.17–0.58 W at those efficiencies, 15–50× less | Calculated | Wrong | Fixed |
| 2026-12-28 | *Switching Regulators* | A boost converter cannot regulate at light load | Many skip pulses and can. Later the page says "some" | [TI TPS61023](https://www.ti.com/lit/ds/symlink/tps61023.pdf) | Misleading | Fixed |
| 2026-12-28 | *Switching Regulators* | An LDO with a few hundred mV of headroom cleans up switching noise | Rejection falls near dropout and is weak at switching frequencies. *Linear Regulators* says so | [TI TLV700](https://www.ti.com/lit/ds/symlink/tlv700.pdf) | Misleading | Fixed |
| 2026-12-28 | *Switching Regulators* | Audible whine is inductor magnetostriction | Ceramic capacitors are as common a cause | *Audible Noise* | Misleading | Fixed |
| 2026-12-28 | *Integrated Analog Devices* | A current mirror depends on equal beta | It depends on matched V_BE and on beta being high. At β = 50 the simple mirror is 4% off even with a perfect match | Calculated | Wrong | Fixed |
| 2026-12-28 | *Integrated Analog Devices* | An IC hot at light load is damaged or counterfeit | Oscillation, latch-up, a reversed supply, and a shorted output come first | Reasoning | Misleading | Fixed |

### Appendix Findings

The order table asks for the 2 appendix files with Fundamentals. That session missed them, so they were checked with Analog. The index page had no findings.

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Formula Reference* | 20 kHz audio at 16-bit quality needs under 1 ns of jitter | 1 ns gives 78 dB. For 96 dB it takes about 130 ps | Calculated | Wrong | Fixed |
| 2026-12-28 | *Formula Reference* | Dipole length 142.5/f is "for each arm" | That is the whole antenna. Each arm is half, 71.25/f. An antenna cut this way resonates at half the frequency | Calculated | Wrong | Fixed |
| 2026-12-28 | *Formula Reference* | Matching for maximum power is important in audio | Same as on *Thévenin & Norton* | *Thévenin & Norton* | Misleading | Fixed |
| 2026-12-28 | *Formula Reference* | Effective aperture is "larger than physical size at low frequencies, which is why" dishes must be larger | The two halves do not follow. For a fixed gain, aperture grows with wavelength squared, so the dish must | Reasoning | Imprecise | Fixed |

### Audio & Signal Processing Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Analog Filtering* | 80 dB one octave up takes a 13th-order filter; 5% and 10% parts give 16–25 kHz | 14th order (13th gives 78 dB), and 17–23 kHz | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Analog Filtering* | At 4× oversampling, rejection is needed at 4× the signal bandwidth | At 7×. The first band that folds onto the signal starts at the sample rate minus the bandwidth | Calculated | Wrong | Fixed |
| 2026-12-28 | *Level Shifting & Conditioning* | A 100 kΩ bias network makes about 4 µV/√Hz | About 40 nV/√Hz, 100 times less. The two resistors in parallel make 29 | Calculated | Wrong | Fixed |
| 2026-12-28 | *Level Shifting & Conditioning* | Clamp diodes to V_ref | Most references cannot absorb current, so an overvoltage lifts the reference itself. Clamp to a supply that can take it | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Level Shifting & Conditioning* | High-voltage divider: 1 MΩ and 10 kΩ, isolation only if mains-connected | A divider does not isolate, so the circuit ground is tied to the high-voltage source, whatever it is. One 1 MΩ resistor failing short puts the full voltage on the input | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Microphone & Sensor Preamps* | Friis formula written with noise figures (NF) | It only works with noise factors, which are linear, not dB. *Formula Reference* has it right | *Formula Reference* | Misleading | Fixed |
| 2026-12-28 | *Microphone & Sensor Preamps* | Phantom power should be blocked for dynamic microphones | A balanced dynamic microphone ignores it. The risk is a miswired or unbalanced cable, and some ribbon microphones | [Wikipedia, Phantom power](https://en.wikipedia.org/wiki/Phantom_power) | Misleading | Fixed |
| 2026-12-28 | *Microphone & Sensor Preamps* | Noise only with a high-impedance source points to input bias current | To input **noise** current. Bias current causes offset | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Gain Staging* | Analog clipping is soft, and op-amps clip progressively | Amplifiers with a lot of feedback, op-amps included, stay clean up to the limit and then clip hard | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Latency & Throughput* | A 4th-order Bessel filter at 20 kHz adds about 30 µs | About 17 µs | Calculated | Wrong | Fixed |
| 2026-12-28 | *Multistage Signal Chains* | Ground loops: "break the loop" | Does not say where. Lifting the mains safety earth is the classic way, and it can kill | *Is There a Ground Loop?* | Unsafe | Fixed |
| 2026-12-28 | *Multistage Signal Chains* | 50/60 Hz hum and harmonics mean a ground loop | Also supply ripple (100/120 Hz) and magnetic or electric pickup | *Is There a Ground Loop?* | Misleading | Fixed |
| 2026-12-28 | *Multistage Signal Chains* | Three 10 Hz high-pass stages combine to 17 Hz | 19.6 Hz | Calculated | Wrong | Fixed |
| 2026-12-28 | *Multistage Signal Chains* | Level table: preamp noise "ref input"; ADC noise floor −118 dBFS | The −80 dBu is at the output. At the ADC it arrives at −90 dBFS and swamps the converter's own −118 | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Digital Filters* | Taps ≈ f_s/Δf, so 4,800 for a 10 Hz transition | That gives only about 22 dB of rejection. For 60 dB it takes about 13,000 | Calculated; fred harris rule of thumb | Misleading | Fixed |
| 2026-12-28 | *Digital Filters* | A pole at 0.999 may quantize to 1.001 | Not in 16 bits, where it moves by 0.00001. With 8-bit coefficients it does reach 1.0. The bigger danger is one high-order section instead of biquads | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Discrete-Time Signals* | Flat-top sidelobes are −44 dB | Depends on the version. A common 5-term one gives −93 dB | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Discrete-Time Signals* | Overlap-add and overlap-save rebuild from windowed blocks | Those two are for FIR filtering, without a tapered window. Windowed blocks need a window that adds up to a constant | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Transforms* | Averaging M spectra lowers the noise floor by √M | The floor stays where it is and gets smoother: its **scatter** falls by √M. Simulated: mean 1.00 both ways, scatter 1.0 to 0.25 for 16 | Calculated | Wrong | Fixed |
| 2026-12-28 | *Transforms* | Most FFTs need a power of 2 | True of many microcontroller libraries. Desktop ones take any length and are fast for small prime factors | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Transforms* | Resolving 10 Hz needs Δf of 10 Hz | With a rectangular window. A Hann window needs about twice the length | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Transforms* | Exceeding dBFS wraps and makes **even** harmonics | A wrapped sine still has only odd ones. What digital clipping adds is aliasing: harmonics above Nyquist fold to unrelated frequencies | Calculated | Wrong | Fixed |
| 2026-12-28 | *Amplitude & Frequency Modulation* | FM: cos(2π[f_c + Δf·x(t)]·t) | Only right if x is constant. The phase is the running integral of the frequency | [Wikipedia, Frequency modulation](https://en.wikipedia.org/wiki/Frequency_modulation) | Wrong | Fixed |
| 2026-12-28 | *Amplitude & Frequency Modulation* | OPAx177 is a chopper op-amp | It is a trimmed bipolar part, sold as an **alternative** to choppers. The OPA188 is zero-drift | [TI OPA177](https://www.ti.com/lit/ds/symlink/opa177.pdf), [TI OPA188](https://www.ti.com/lit/ds/symlink/opa188.pdf) | Wrong | Fixed |
| 2026-12-28 | *Amplitude & Frequency Modulation* | Envelope detector must be "slow enough to follow the carrier" | Slow enough to **hold** between carrier peaks | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Digital Modulation & Data Encoding* | 8b/10b is used in S/PDIF, and doubles bandwidth | S/PDIF uses biphase mark, which does double it. 8b/10b adds 25%, as the page says elsewhere | [Wikipedia, S/PDIF](https://en.wikipedia.org/wiki/S/PDIF) | Wrong | Fixed |
| 2026-12-28 | *Digital Modulation & Data Encoding* | 2–5 ns of TOSLINK jitter is acceptable for 16-bit audio | Only because the receiver's PLL filters most of it. On the converter clock, 1 ns limits 20 kHz to 78 dB | Calculated | Misleading | Fixed |
| 2026-12-28 | *Pulse-Based Encoding* | A Class D filter is the speaker's inductance, "sometimes" with an LC | Most have an LC filter. Filterless designs are low-power with short leads | Same as *Speakers & Buzzers* | Misleading | Fixed |
| 2026-12-28 | *Pulse-Based Encoding* | 25–50% efficiency for Class A/B | That is Class A. *The Fork* gives 50–65% for Class AB | *The Fork* | Imprecise | Fixed |
| 2026-12-28 | *Clocking & Jitter* | PLL output jitter is at least the input jitter | A PLL filters input jitter above its loop bandwidth. That is how jitter cleaners work, and the page says so earlier | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Clocking & Jitter* | Lists the Si5351 as a clock distribution chip | It is a PLL-based generator with 70 ps typical period jitter. A fan-out buffer is what is meant | [Skyworks Si5351](https://www.skyworksinc.com/-/media/Skyworks/SL/documents/public/data-sheets/Si5351-B.pdf) | Misleading | Fixed |
| 2026-12-28 | *Clocking & Jitter* | USB audio arrives every 1 ms | At full speed. High-speed USB uses 125 µs | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Measurement & Perception* | Odd harmonics are dissonant | The 3rd is an octave and a fifth, and the 5th a major third. It is the high ones, from the 7th up, that clash. Also on *Formula Reference* and in the glossary | Calculated | Wrong | Fixed |
| 2026-12-28 | *Measurement & Perception* | Tube amplifiers make mostly even harmonics | Single-ended ones do. A push-pull stage cancels them | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Measurement & Perception* | A-weighting always gives better numbers | Nearly always. White noise gains 2 dB, but noise between 2 and 5 kHz reads 1 dB worse | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Quantization Effects* | A noise floor below the theoretical limit means missing bandwidth | On an FFT it is normal: each bin holds only a small share of the noise | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Analog-to-Digital Converters* | DNL above 1 LSB means missing codes. Also on *Digital-to-Analog Converters* and in the glossary | A code goes missing at −1 LSB. +2 LSB is one wide step. TI says "a possibility" | [TI SLAA013](https://www.ti.com/lit/an/slaa013/slaa013.pdf) | Misleading | Fixed |
| 2026-12-28 | *Analog-to-Digital Converters* | A delta-sigma's digital filter is an inherent anti-alias filter | It cannot remove signals near the modulator clock, which have already folded. A simple RC is still needed | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Digital-to-Analog Converters* | R-2R ladders are monotonic by design. Said twice | Only if the resistors match well enough, as the page says next. Resistor-string DACs are. The glossary has it too | [Wikipedia, Resistor ladder](https://en.wikipedia.org/wiki/Resistor_ladder); Reasoning | Wrong | Fixed |
| 2026-12-28 | *Digital-to-Analog Converters* | 1 ns of jitter on a 62.5 kHz PWM limits it to 10 bits | About 12 bits (72 dB) | Calculated | Wrong | Fixed |
| 2026-12-28 | *Sampling Theory* | 10 MHz with 1 MHz bandwidth can be sampled at 2+ MHz | Only in certain windows: 2.10–2.11 MHz, 2.33–2.38 MHz, and so on | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Frequency-Domain View* | Quiet room to rock concert is a million to one in power | That is 60 dB. From 30–40 dB to 110 dB is 10 million or more | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Time-Domain Signals* | A 1 kHz square wave through 5 kHz looks almost sinusoidal | The 3rd and 5th harmonics still pass, so it looks like a rounded square. It takes about 1–2 kHz | Calculated | Wrong | Fixed |

### Radio & RF Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Frequency vs Wavelength* | FR4 has an effective dielectric constant of about 4.4, so 14.3 cm at 1 GHz | That is the bulk value, right for stripline. Microstrip sees about 3.3, so 16.5 cm | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Lumped vs Distributed Systems* | 1 cm at 1 GHz is past the λ/10 boundary | The page works it out as 0.061 λ. λ/10 is 1.65 cm | Calculated | Wrong | Fixed |
| 2026-12-28 | *Phase, Delay & Timing in Physical Space* | A 15 cm PCB trace at 1 GHz is half a cycle behind | That is free space. On FR4 microstrip it is about 0.9 of a cycle | Calculated | Wrong | Fixed |
| 2026-12-28 | *Phase, Delay & Timing in Physical Space* | A 15 cm ground clip at 500 MHz is 45 degrees | A quarter of 60 cm: 90 degrees | Calculated | Wrong | Fixed |
| 2026-12-28 | *Skin Effect & Proximity Effect* | The bottom of a trace carries less current than the top | On microstrip the current crowds onto the bottom, facing the plane. The page says so further down | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Skin Effect & Proximity Effect* | Use thin "flash gold" for low loss | In ENIG the thin gold sits on lossy, often magnetic, nickel, and the current then flows in the nickel | Reasoning | Misleading | Fixed |
| 2026-12-28 | *When Short Wires Stop Being Short* | 10 cm at 1 kHz is 0.000003 λ; 10 cm reaches λ/10 at 600 MHz in free space; 5 cm at 1 GHz is nearly a third of a wavelength | 0.0000003 λ, 300 MHz, and a sixth | Calculated | Wrong | Fixed |
| 2026-12-28 | *When Short Wires Stop Being Short* | A thicker wire has more inductance per length | Less, though only slightly | Reasoning | Wrong | Fixed |
| 2026-12-28 | *When Short Wires Stop Being Short* | 6.3 Ω of reactance changes a 50 Ω termination by 12% | It adds at right angles, so the magnitude changes by under 1%. The return loss is still about 24 dB | Calculated | Misleading | Fixed |
| 2026-12-28 | *When Short Wires Stop Being Short* | Probe ground lead of "3 cm" resonates at 500 MHz as a quarter-wave antenna | The lead is 10–15 cm, and its inductance rings with the probe capacitance at about 100–150 MHz | Calculated; *Ground Connection* | Wrong | Fixed |
| 2026-12-28 | *When Short Wires Stop Being Short* | A via through 1.6 mm has 0.2–0.5 nH, so 12–31 Ω at 10 GHz | About 1.3 nH, so about 80 Ω | Calculated | Wrong | Fixed |
| 2026-12-28 | *When Short Wires Stop Being Short* | Unused 0402/0603 pads are resonant stubs at GHz | A pad about 1 mm long resonates at tens of GHz. Below that it is extra shunt capacitance | Calculated; reasoning | Misleading | Fixed |
| 2026-12-28 | *Why RF Problems Feel Non-Local* | 75 cm at 100 MHz is a half-wavelength antenna | A quarter wavelength | Calculated | Wrong | Fixed |
| 2026-12-28 | *Why RF Problems Feel Non-Local* | A hand near a circuit adds 100 pF, 16 Ω at 100 MHz | The 100 pF is body to ground. The hand couples through a few pF in series with it | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Why RF Problems Feel Non-Local* | Two traces 0.2 mm apart for 1 cm have 0.5–1 pF between them | That is high. Over a close ground plane it is nearer 0.1 pF | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Cables as Components* | Coax loss table: RG-58 is 18 dB per 100 m at 1 GHz, and so on | Those are dB per 100 feet, so 3.3 times too low. RG-58 is about 56 and RG-174 about 105. The examples built on them are wrong too | [Würth ANE016](https://www.we-online.com/components/media/o714718v410%20ANE016a%20EN.pdf), [cable table](https://www.febo.com/reference/cable_data.html); Calculated | Wrong | Fixed |
| 2026-12-28 | *Cables as Components* | F connector: DC to 1 GHz | At least 2.15 GHz, which its own "satellite" use needs | [Wikipedia, F connector](https://en.wikipedia.org/wiki/F_connector) | Wrong | Fixed |
| 2026-12-28 | *Cables as Components* | Mixing 50 and 75 Ω connectors gives 6 dB return loss | 14 dB. Also on *Characteristic Impedance* | Calculated | Wrong | Fixed |
| 2026-12-28 | *Cables as Components* | Return loss that improves on a shorter cable shows loss was hiding a mismatch | It gets worse. Less loss hides less | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Cables as Components* | A coil of coax acts as an inductor to the signal | Only to common-mode current on the outside of the shield. The signal inside is not affected | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Cables as Components* | A perfect 50 Ω load can look like 40 + j15 at the end of a cable | Not through 50 Ω cable. The load must be off 50 Ω at that frequency, or the cable must be | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Characteristic Impedance* | USB and PCIe are 100 Ω differential | USB is 90 Ω, and PCIe 85 or 100 Ω | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Characteristic Impedance* | Microstrip on 0.2 mm FR4: 0.3 mm is 50 Ω, 0.15 mm is 75, 0.45 mm is 37 | About 58, 81 and 45 Ω. 50 Ω needs about 0.38 mm. Also on *Coax, Twisted Pair, Microstrip & Stripline* | Calculated | Wrong | Fixed |
| 2026-12-28 | *Characteristic Impedance* | 50 feet of RG-58 has 1.5 Ω in the centre and 0.5 Ω in the shield | About 0.5 and 0.2 Ω | Calculated; reasoning | Imprecise | Fixed |
| 2026-12-28 | *Characteristic Impedance* | 10% narrower adds 5 Ω; two loosely coupled 55 Ω traces make 100 Ω | About 3.5 Ω, and 110 Ω | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Coax, Twisted Pair, Microstrip & Stripline* | The same coax loss table | Same error, per 100 feet | [Würth ANE016](https://www.we-online.com/components/media/o714718v410%20ANE016a%20EN.pdf), [cable table](https://www.febo.com/reference/cable_data.html) | Wrong | Fixed |
| 2026-12-28 | *Coax, Twisted Pair, Microstrip & Stripline* | RG-58 carries other modes from 11 GHz | From about 33 GHz. Loss makes it useless long before that | Calculated | Wrong | Fixed |
| 2026-12-28 | *Measuring Transmission Lines* | Z0 from V_source measured into a matched load | The formula needs the open-circuit voltage, which is twice that | Calculated | Wrong | Fixed |
| 2026-12-28 | *Measuring Transmission Lines* | Water ingress shows as a gradual impedance rise | Water raises the capacitance, so it lowers Z0. A gradual rise is usually series resistance | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Measuring Transmission Lines* | A deep S11 null is a stub resonance | A null in S11 is a good match. A stub shows as a null in S21 | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Measuring Transmission Lines* | Ringing period is twice the propagation delay | Four times, with a low-impedance driver and an open end | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Measuring Transmission Lines* | A series-terminated line shows two steps at the load | One full step at the load. The two steps are at the source | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Measuring Transmission Lines* | TDR below 50 ps gives sub-millimetre resolution | By the page's own figures, 35 ps gives 2.5 mm. It takes under about 14 ps | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Reflections, Standing Waves & VSWR* | An open 15 cm trace rings at 560 MHz | About 280 MHz. The far end reflects upright and the driver inverted, so a cycle takes two round trips | Calculated | Wrong | Fixed |
| 2026-12-28 | *Reflections, Standing Waves & VSWR* | Terminate rather than slow the edge | A slower edge is a real fix when the receiver allows it. If the edge is long next to the delay, the line stops ringing | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Termination Strategies* | Series termination gives a half-then-full staircase at the far end | The far end sees one full step. The staircase is at the source and along the line | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Termination Strategies* | Two 50 Ω resistors to ground terminate only the common mode | They terminate both, as the page's own tip says | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Termination Strategies* | A charged AC-termination capacitor is ineffective until the next edge | That is its normal idle state, and it terminates the next edge. The limit is a time constant too short for the round trip | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Termination Strategies* | Standing waves reach twice the source voltage; the receiver sees half | Twice the incident wave. It is half only when the source impedance equals the line | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *What Makes a Transmission Line* | 50 Ω microstrip is 370 nH/m and 150 pF/m, 0.44c | About 300 nH/m and 120 pF/m, 0.55c, as other pages here say | Calculated | Wrong | Fixed |
| 2026-12-28 | *What Makes a Transmission Line* | λ/10 on FR4: 8.5 cm at 100 MHz, 0.85 cm at 1 GHz | 16.5 cm and 1.65 cm. The whole table is half what it should be | Calculated | Wrong | Fixed |
| 2026-12-28 | *Broadband vs Narrowband Matching* | A minimum-loss pad from 50 to 200 Ω loses 6 dB, three quarters of the power | 11.4 dB, or 93% | Calculated | Wrong | Fixed |
| 2026-12-28 | *Broadband vs Narrowband Matching* | VSWR under 2 from 102–186 MHz (200 Ω) and 128–161 MHz (1000 Ω) | 105–175 and 131–155 MHz. Two sections to 450 Ω give nearly three times the width, not two | Calculated, sweeping the network | Imprecise | Fixed |
| 2026-12-28 | *Matching Antennas, Amplifiers & Filters* | A 146 MHz dipole is 90 + j40 at 148 MHz | About 77 + j15. The change was nearly three times too fast | Calculated; reasoning | Imprecise | Fixed |
| 2026-12-28 | *Power Transfer vs Voltage Transfer* | λ/10 in 50 Ω coax is 20 cm at 150 MHz; 1 m is a full wave at 300 MHz | Those leave out the velocity factor: 13 cm, and one and a half waves | Calculated | Wrong | Fixed |
| 2026-12-28 | *Power Transfer vs Voltage Transfer* | 50% efficiency is the point of RF matching; short cables need no matching | Real power amplifiers present a chosen load and beat 50%. Below λ/10 the line needs no matching, but power transfer still depends on source and load | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Power Transfer vs Voltage Transfer* | An audio output driving 50 Ω line creates reflections | Not at audio, as the page says earlier. The cable just looks like a capacitor | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Real-World Compromises & Tolerances* | X7R loses capacitance with voltage by the piezoelectric effect | It is ferroelectric saturation of the dielectric | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Real-World Compromises & Tolerances* | A slightly detuned match is more robust | A perfect match is the flattest point, so small shifts cost least there. What helps is lower Q | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Real-World Compromises & Tolerances* | 1.25 dB is less than a connector or a metre of coax at UHF | A connector is about 0.1 dB, and a metre of RG-58 about 0.35 dB at 430 MHz | [cable table](https://www.febo.com/reference/cable_data.html); Reasoning | Wrong | Fixed |
| 2026-12-28 | *Simple Matching Networks* | Component table: 50 to 75 Ω and 50 to 300 Ω rows | 38.8 nH and 10.3 pF; 2.54 µH and 169 pF. The other rows are right | Calculated | Wrong | Fixed |
| 2026-12-28 | *Simple Matching Networks* | Pi network: R_virtual = R_low(Q² + 1), and the shunt elements combine | R_high/(Q² + 1), below both ends, and the two series elements combine | Calculated | Wrong | Fixed |
| 2026-12-28 | *Simple Matching Networks* | The series element can go on either side | For two resistances the shunt element always goes across the higher one. The two solutions swap L and C | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Simple Matching Networks* | Loss comes from component Q, not network Q; a pi gives any Q | Loss is roughly network Q over component Q. A pi or T can only raise Q above the L-network value | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Simple Matching Networks* | The nearest E24 values to 9.6 pF are 8.2 and 10 | 9.1 is an E24 value | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Smith Chart Intuition* | 200 Ω to 50 Ω by series C, then shunt L | A series part from r = 4 never reaches the g = 1 circle. It is shunt L, then series C | Calculated | Wrong | Fixed |
| 2026-12-28 | *Smith Chart Intuition* | Inductive means electrically short, capacitive means long | The other way round, as *Antenna Tuning Experiments* and *Matching Antennas* say | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Why Mismatches Cause Reflections* | A lossy matched cable has low return loss | High return loss. Low would mean a bad match | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Antenna Tuning & Trimming* | A loading coil at the tip is most efficient | Almost no current flows at the tip, so a coil there does almost nothing. Above the centre is about best | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Antenna Tuning & Trimming* | Trimming example: 10% long, 138 MHz, then 2, 1.5 and 0.5 cm | 138 MHz is 6% long. The cuts that fit are 1.5, 1.0 and 0.3 cm per arm | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Common Antenna Types* | Axial helix bandwidth 15–25% | Usually given as a circumference of 3/4 to 4/3 of a wavelength, about 55% | [US 5,081,469](https://patents.google.com/patent/US5081469A/en) | Imprecise | Fixed |
| 2026-12-28 | *Ground Planes & Counterpoise* | 40 × 30 mm is about a credit card; losing 3–6 dB is half to a quarter of the power | A card is 85 × 54 mm. 3–6 dB is half to three quarters lost | Calculated | Wrong | Fixed |
| 2026-12-28 | *Measuring Antennas Without a Lab* | The far field of a 146 MHz dipole starts at 1 m | 2D²/λ is not enough for small antennas. It must also be several wavelengths, so 6 m or more | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Polarization & Orientation* | HF systems typically use circular polarization | Most use linear antennas and accept the fading | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Radiation Resistance & Efficiency* | 1 mm copper wire: 0.08 Ω/m at DC and 0.26 at 100 MHz | 0.021 and 0.83 | Calculated | Wrong | Fixed |
| 2026-12-28 | *Radiation Resistance & Efficiency* | Chu table: Q of 5 at ka = 0.5 and 15 at 0.3 | 10 and 40 by the formula above it. ka is 2π times the radius in wavelengths, not the size in wavelengths | Calculated | Wrong | Fixed |
| 2026-12-28 | *Radiation Resistance & Efficiency* | A 1/10-wave monopole has 2 Ω, a 1/50-wave antenna 0.005 Ω | About 4 Ω and 0.08 Ω. The efficiency of the tiny one stays under 1% because its loading coil loses far more than 1 Ω | Calculated; reasoning | Wrong | Fixed |
| 2026-12-28 | *Radiation Resistance & Efficiency* | Going from 4 to 32 radials gains 3–6 dB | True of short verticals. For a full quarter wave, the notebook's own ground-loss table gives about 1 dB | Calculated | Misleading | Fixed |
| 2026-12-28 | *What an Antenna Actually Does* | A 7 MHz dipole has an aperture of 218 m² | About 240 | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Common Layout Mistakes That Kill RF Performance* | 90 Ω trace: 8 dB return loss at every point along it | 10.9 dB, and only at its two ends | Calculated | Wrong | Fixed |
| 2026-12-28 | *Common Layout Mistakes That Kill RF Performance* | 50 × 50 mm planes in FR4 first resonate at 2 GHz | About 1.4 GHz | Calculated | Wrong | Fixed |
| 2026-12-28 | *Return Paths & Ground Strategy* | Return current spreads over three trace widths, from 100 MHz | The height sets the spread: about 80% lies within three heights either side. It starts well below 100 MHz | Calculated; reasoning | Misleading | Fixed |
| 2026-12-28 | *RF Connectors & Transitions* | SMA handles 0.5–1 W at 18 GHz | About 100 W by one reference. Published ratings vary a lot | [RF Essentials](https://rfessentials.com/resources/connector-power-handling/); a [Fairview article](https://www.fairviewmicrowave.com/blog/SMA-Coaxial-Connector-Power-Handling---Features.html) gives both 1 W and 100 W | Wrong | Fixed |
| 2026-12-28 | *RF Connectors & Transitions* | Precision BNC reaches 11 GHz | BNC is given as DC to 4 GHz. TNC, its threaded relative, goes higher | [Wikipedia, BNC](https://en.wikipedia.org/wiki/BNC_connector) | Wrong | Fixed |
| 2026-12-28 | *RF Connectors & Transitions* | At 2.4 GHz, RG-316 loses 0.9 dB/m, RG-58 0.6, LMR-240 0.35, semi-rigid 0.7 | About 1.4, 1.0, 0.42 and 1.1. The first two were 1 GHz figures | [Würth ANE016](https://www.we-online.com/components/media/o714718v410%20ANE016a%20EN.pdf), [cable table](https://www.febo.com/reference/cable_data.html); Calculated | Wrong | Fixed |
| 2026-12-28 | *Shielding & Isolation Techniques* | −100 dBm is 0.01 pW | 0.1 pW | Calculated | Wrong | Fixed |
| 2026-12-28 | *Shielding & Isolation Techniques* | Doubling the distance gains 6–9 dB in the near field | 12–18 dB for fields falling as 1/r² to 1/r³. 6 dB is the far field | Calculated | Wrong | Fixed |
| 2026-12-28 | *Shielding & Isolation Techniques* | A 20 × 20 mm can first resonates at 5–7 GHz | About 10.6 GHz empty. The board and parts inside bring it down | Calculated | Wrong | Fixed |
| 2026-12-28 | *Shielding & Isolation Techniques* | A 2.5 mm hole has more area than a 0.5 × 10 mm slot | They are the same, about 5 mm² | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Via Placement & Stitching* | A via through 62 mil has 0.7–1.0 nH | About 1.3 nH by the formula on the page | Calculated | Wrong | Fixed |
| 2026-12-28 | *Via Placement & Stitching* | A 52 mil via stub resonates around 18 GHz | About 27 GHz bare. Pads and antipads pull it lower | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Mixers & Frequency Translation* | Passive mixer IP3 is 1–10 dB above the LO drive, and also equal to it | Two figures on one page. A few dB above is usual | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Mixers & Frequency Translation* | The maximum safe RF input is 5–10 dB below the LO drive | That is where it compresses. Damage is a separate, higher rating | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Oscillators & Phase Noise* | OCXO stability ±0.01–0.1 ppb | Typically ±1–100 ppb. Ageing alone is about 10 ppb a year | [Wikipedia, Crystal oven](https://en.wikipedia.org/wiki/Crystal_oven); *Frequency Counter* | Wrong | Fixed |
| 2026-12-28 | *Oscillators & Phase Noise* | A wider PLL loop lets through more VCO noise; shoulders mean the loop is too wide | A wider loop suppresses more VCO noise and passes more reference noise. Shoulders usually mean too little phase margin | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Reading RF Datasheets* | Any impedance inside a stability circle causes oscillation | The unstable side can be inside or outside, and it only makes oscillation possible | Reasoning | Wrong | Fixed |
| 2026-12-28 | *RF Amplifiers & Gain Blocks* | PGA-103+: 20 dB, NF 0.5, P1dB +16.5 dBm | At 1 GHz and 5 V: 16.2 dB, 0.6 dB, +22.5 dBm | [Datasheet](https://www.minicircuits.com/pdfs/PGA-103+.pdf) | Wrong | Fixed |
| 2026-12-28 | *Switches, Attenuators & Couplers* | PIN diode switches work from DC | At low frequency the diode rectifies instead of acting as a resistor | [Wikipedia, PIN diode](https://en.wikipedia.org/wiki/PIN_diode) | Wrong | Fixed |
| 2026-12-28 | *Switches, Attenuators & Couplers* | A T/R switch needs 120 dB; −10 dBm damages many LNAs | A receiver that is off during transmit only has to survive. −10 dBm overloads most LNAs, but damage usually starts higher | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Antenna Height & Placement Effects* | Recommends roofs, towers and raising a telescoping mast, with no hazard named | A mast touching a power line kills people. Outdoor antennas also need lightning grounding, and transmitting ones an exposure check | [NC Dept. of Labor](https://www.labor.nc.gov/electrical-and-overhead-powerlines) (10 feet, more above 50 kV), [47 CFR 97.13](https://www.law.cornell.edu/cfr/text/47/97.13) | Unsafe | Fixed |
| 2026-12-28 | *Antenna Height & Placement Effects* | 15 m of RG-58 at 2.4 GHz loses 12 dB | About 15 dB | [cable table](https://www.febo.com/reference/cable_data.html); Calculated | Imprecise | Fixed |
| 2026-12-28 | *Frequency-Dependent Propagation* | 25 mm/hr rain costs 5 dB/km at 10 GHz and 15 at 20 GHz | About 0.7 and 2.8 | [ITU-R P.838-3](https://www.itu.int/dms_pubrec/itu-r/rec/p/R-REC-P.838-3-200503-I!!PDF-E.pdf); Calculated | Wrong | Fixed |
| 2026-12-28 | *Frequency-Dependent Propagation* | Everything below 1 GHz is less than one 5G millimetre-wave channel | Not at 24–48 GHz, where channels stop at 400 MHz. Only the 57–71 GHz band has wider ones | [Wikipedia, 5G NR bands](https://en.wikipedia.org/wiki/5G_NR_frequency_bands) | Imprecise | Fixed |
| 2026-12-28 | *Near-Field vs Far-Field* | Far field: 1.5 m at 433 MHz, 1.2 m at 915, 2 m at 2.4 GHz, 8 m for a 30 cm dish | 2D²/λ gives 3 cm, 14 cm, 16 cm and 3.5 m, and the first three are then set by wavelength. The page later says 3.5 m itself | Calculated | Wrong | Fixed |
| 2026-12-28 | *Reflections, Diffraction & Multipath* | Multipath differs from A to B and from B to A | The channel is reciprocal. Noise, power and receivers differ | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Weather, Materials & Environment* | Rain table at 10 and 20 GHz; 10 dB for 1 km at 38 GHz | Heavy rain at 10 GHz is 1.7 dB/km, not 0.5 | [ITU-R P.838-3](https://www.itu.int/dms_pubrec/itu-r/rec/p/R-REC-P.838-3-200503-I!!PDF-E.pdf); Calculated | Imprecise | Fixed |
| 2026-12-28 | *Weather, Materials & Environment* | 10 m of trees costs 10–20 dB at 2.4 GHz and 30–50 at 28 GHz | A common model gives about 6 and 12 dB. Measurements spread widely | [Wikipedia, Weissberger's model](https://en.wikipedia.org/wiki/Weissberger%27s_model); Calculated | Misleading | Fixed |
| 2026-12-28 | *Weather, Materials & Environment* | Arizona needs far less rain margin than Seattle | Margin follows short heavy bursts, not yearly totals. Seattle gets drizzle and Arizona gets storms | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Directional Couplers & Power Meters* | Forgetting 2 dB of cable loss makes the reading 2 dB high | 2 dB low | Calculated | Wrong | Fixed |
| 2026-12-28 | *Directional Couplers & Power Meters* | dBm is 1 mW into 50 Ω; reflected over forward power is the reflection coefficient | dBm is a power, whatever the impedance. The ratio is the coefficient squared | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Spectrum Analyzers* | A 1 Hz sweep over 1 GHz takes hours | About 80 years. 1 kHz takes 40 minutes | Calculated | Wrong | Fixed |
| 2026-12-28 | *Spectrum Analyzers* | 3 feet of RG-174 at 1 GHz loses 1.5 dB; 14 bits give 84 dB of spurious-free range | 1 dB; and 84 dB is signal-to-noise, not spurious-free range | [Würth ANE016](https://www.we-online.com/components/media/o714718v410%20ANE016a%20EN.pdf); Calculated | Imprecise | Fixed |
| 2026-12-28 | *Spectrum Analyzers* | Overload covers only RF power | DC also destroys many inputs. Check the DC rating or use a DC block | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Using Oscilloscopes at RF* | The standard probe ground lead is 20–25 nH, 15 Ω at 100 MHz | A 15 cm lead is about 150 nH, 94 Ω, and rings near 120 MHz. Also on *Probing Without Destroying* | Calculated; *Ground Connection* | Wrong | Fixed |
| 2026-12-28 | *Vector Network Analyzers* | The NanoVNA makes full two-port measurements | It drives one port, so it gives S11 and S21. For S22 and S12, turn the part round | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Vector Network Analyzers* | 10 feet of RG-58 loses 1 dB at 100 MHz and 3 at 1 GHz | About 0.4 and 1.7 | [Würth ANE016](https://www.we-online.com/components/media/o714718v410%20ANE016a%20EN.pdf), [cable table](https://www.febo.com/reference/cable_data.html); Calculated | Wrong | Fixed |
| 2026-12-28 | *Vector Network Analyzers* | Phase noise limits deep S11 nulls | Calibration does: the quality of the 50 Ω load and the directivity left over | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Vector Network Analyzers* | No word on what must not be connected | A transmitter, or static on a long outdoor antenna, can destroy the ports | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Debugging Oscillations, Noise & Spurs* | Vias are 0.1–0.5 nH and traces 0.5–1 nH/mm | About 1.3 nH through a 1.6 mm board, and about 0.3 nH/mm over a close plane | Calculated | Wrong | Fixed |
| 2026-12-28 | *Debugging Oscillations, Noise & Spurs* | BJT gain rises with heat, so warm amplifiers oscillate | β rises, but at a fixed current RF gain falls. Many amplifiers are least stable cold | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Debugging Oscillations, Noise & Spurs* | 10 Ω and 100 pF to ground on an RF output spares the wanted signal | At 100 MHz that is about 19 Ω across the output. It only suits signals far below the oscillation | Calculated | Misleading | Fixed |
| 2026-12-28 | *Field-Expedient RF Measurement* | A #47 lamp glows dimly at 1 W and brightly at 5 W | It is rated 6.3 V, 150 mA: 0.95 W. 5 W burns it out and leaves the transmitter with no load | Calculated | Wrong | Fixed |
| 2026-12-28 | *Field-Expedient RF Measurement* | Compare antennas by SDR signal level | Only with automatic gain control off. AGC hides the difference. Also on *SDR-Based Experiments* | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Probing Without Destroying the Circuit* | 1 pF added to 10 pF shifts 100 MHz by 10%, to 95 MHz | 5% | Calculated | Wrong | Fixed |
| 2026-12-28 | *Probing Without Destroying the Circuit* | Six inches of ground lead is 20–25 nH | About 150 nH | Calculated; *Ground Connection* | Wrong | Fixed |
| 2026-12-28 | *Common SDR Architectures* | HackRF One is single-conversion | It mixes to about 2.6 GHz, then converts that to baseband: two conversions | [HackRF docs](https://hackrf.readthedocs.io/en/latest/hardware_components.html) | Wrong | Fixed |
| 2026-12-28 | *I/Q Signals & Quadrature* | Q is the signal times +sin, and s = I + jQ | That pair gives a mirrored spectrum. Q needs −sin | Calculated | Wrong | Fixed |
| 2026-12-28 | *I/Q Signals & Quadrature* | The R820T tuner does quadrature conversion | It gives one low IF. The RTL2832U makes I and Q digitally | [Airspy R2](https://airspy.com/airspy-r2/), same tuner family; Reasoning | Wrong | Fixed |
| 2026-12-28 | *I/Q Signals & Quadrature* | QPSK is used in GPS and early LTE; on retuning, images jump | The GPS civil signal is BPSK, and LTE still uses QPSK. An image moves smoothly, the wrong way | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *I/Q Signals & Quadrature* | Gain imbalance stretches each cluster into an ellipse | It stretches the whole constellation. Clusters smeared along an arc point to phase noise | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Sampling Theory at RF* | 65–75 MHz sampled at 20 MSPS lands cleanly at 5–15 MHz | 20 MSPS only holds 0–10 MHz, and the band folds onto itself at 70 MHz. 32 MSPS works, giving 1–11 MHz | Calculated | Wrong | Fixed |
| 2026-12-28 | *Sampling Theory at RF* | A signal that does not move on retuning is an alias | An alias moves at the wrong rate or the wrong way. One that never moves is made inside the receiver | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Sampling Theory at RF* | A 1-bit converter reaches 16 bits by oversampling and decimation | That needs noise shaping as well. Oversampling alone gives half a bit per doubling | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Practical SDR Tools & Workflows* | Decode NOAA APT images at 137 MHz | The last APT satellite was shut down on August 19, 2025. Meteor-M LRPT is the usual replacement | [NOAA](https://ospo.noaa.gov/operations/poes/status.html), [Wikipedia, APT](https://en.wikipedia.org/wiki/Automatic_picture_transmission) | Wrong | Fixed |
| 2026-12-28 | *SDR as a Learning Instrument* | NOAA 15, 18 and 19 send APT; it is a good first project | All are shut down. The page now points to Meteor-M | [NOAA](https://ospo.noaa.gov/operations/poes/status.html), [Wikipedia, APT](https://en.wikipedia.org/wiki/Automatic_picture_transmission) | Wrong | Fixed |
| 2026-12-28 | *SDR as a Learning Instrument* | LRPT is at 1.7 GHz | LRPT is at 137 MHz. HRPT is at 1.7 GHz | Reasoning | Wrong | Fixed |
| 2026-12-28 | *SDR as a Learning Instrument* | Decode and read pager messages; receiving is generally legal | US law protects messages sent over a common carrier, except tone-only pages. Reading strangers' pages can be a crime | [18 USC 2510(16)](https://www.law.cornell.edu/uscode/text/18/2510), [2511](https://www.law.cornell.edu/uscode/text/18/2511) | Misleading | Fixed |
| 2026-12-28 | *SDR as a Learning Instrument* | FM broadcast is vertically polarized | Often circular or mixed in the US | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Antenna Tuning Experiments* | The dipole resonates at 152 MHz until trimmed | Trimming raises the frequency, so it starts low, at 139.5 MHz as in the page's own table | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Antenna Tuning Experiments* | Start at 53 cm per leg for 146 MHz | That is nearly 9% long. 51 cm is 5% long and gives the 139.5 MHz in the table | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Antenna Tuning Experiments* | A 73 Ω dipole shows over 20 dB return loss; 38 + j5 Ω shows 11 | 14.6 and 16.6 dB. Several other values did not match their impedances | Calculated | Wrong | Fixed |
| 2026-12-28 | *Antenna Tuning Experiments* | Impedance peaks at half a wavelength above ground | At about a third of a wavelength, near 98 Ω over a perfect ground | Calculated from the image antenna | Wrong | Fixed |
| 2026-12-28 | *Antenna Tuning Experiments* | 25.7 cm is a 292 MHz monopole, "about half that" for 2 m | About double: 49 cm | Calculated | Wrong | Fixed |
| 2026-12-28 | *Antenna Tuning Experiments* | A 15 cm monopole at 146 MHz is 60% of full size, −j150 Ω, tuned by 0.16 µH | 15 cm is 30%. 60% is 31 cm, about −j270 Ω and 0.29 µH | Calculated | Wrong | Fixed |
| 2026-12-28 | *Antenna Tuning Experiments* | Trimming moves the point clockwise | Counterclockwise. Removing inductive reactance is like lowering the frequency | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Enclosure Effects on RF Systems* | The lowest cavity mode is where the longest side is half a wavelength; 1.6 and 2.7 GHz | It depends on the two longest sides. 1.8 and 2.9 GHz by the formula on the page | Calculated | Wrong | Fixed |
| 2026-12-28 | *Enclosure Effects on RF Systems* | A 1 mm gap leaks at GHz | The length of the gap matters, not its width | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Lessons Learned from Real Builds* | Receiving is legal everywhere | Not so. See the pager row. Also on *Simple Transmitters & Receivers* | [18 USC 2511](https://www.law.cornell.edu/uscode/text/18/2511) | Wrong | Fixed |
| 2026-12-28 | *RF Mistakes & Postmortems* | 10 cm of trace is 10 nH | About 30 nH over a close plane, up to 100 without one | Calculated | Wrong | Fixed |
| 2026-12-28 | *RF Mistakes & Postmortems* | A 300 MHz transistor "still had 6–8 dB" at 430 MHz | Current gain is below 1 above fT. Power gain can last a little longer | Reasoning | Misleading | Fixed |
| 2026-12-28 | *RF Mistakes & Postmortems* | A 30 mm slot is close to a 62.5 mm half wave | It is half of that. FR4 on the slot shortens the half wave to roughly 38 mm, which is why 30 mm still radiates | Calculated | Wrong | Fixed |
| 2026-12-28 | *SDR-Based Experiments* | Receive NOAA APT images | Shut down in 2025 | [NOAA](https://ospo.noaa.gov/operations/poes/status.html), [Wikipedia, APT](https://en.wikipedia.org/wiki/Automatic_picture_transmission) | Wrong | Fixed |
| 2026-12-28 | *SDR-Based Experiments* | A 14-bit Airspy | 12-bit | [Airspy R2](https://airspy.com/airspy-r2/) | Wrong | Fixed |
| 2026-12-28 | *SDR-Based Experiments* | Dropped samples show as vertical gaps; US FM uses even channels | Horizontal, since time runs down the waterfall. US stations use odd tenths | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Simple Transmitters & Receivers* | Part 15 allows 200 µV/m at 3 m at HF | That is the 216–960 MHz limit. At 1.7–30 MHz it is 30 µV/m at 30 m | [47 CFR 15.209](https://www.law.cornell.edu/cfr/text/47/15.209) | Wrong | Fixed |
| 2026-12-28 | *Simple Transmitters & Receivers* | Oscillator harmonics are the odd ones | A real collector waveform is lopsided, so the 2nd harmonic is usually there too. 14 MHz is an amateur band as well | Reasoning | Misleading | Fixed |

### Digital Electronics Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Boolean Logic* | NAND-only is common in ASIC design and simplifies manufacturing | Standard cell libraries have hundreds of different cells, and synthesis mixes them | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Boolean Logic* | Unsimplified expressions use more LUTs in an FPGA | Synthesis simplifies first, and one LUT holds any function of its inputs. What costs LUTs is the number of inputs | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Boolean Logic* | For larger functions, tools use Quine-McCluskey, which scales | It grows exponentially. Real tools use heuristic and multi-level methods | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Combinational Logic* | With inputs 3 and 7 active, the 74HC148 outputs 7 | Its inputs and outputs are active LOW, so the pins read 000 | [TI SN74HC148](https://www.ti.com/lit/ds/symlink/sn74hc148.pdf) | Imprecise | Fixed |
| 2026-12-28 | *Combinational Logic* | Fix the hazard in AB + AB' with "the term that bridges the two", never named | The term is A | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Latches & Flip-Flops* | A hold violation happens when the clock reaches the downstream flip-flop first | When it reaches it later. *Clocks* has it right | [Wikipedia, Clock skew](https://en.wikipedia.org/wiki/Clock_skew) | Wrong | Fixed |
| 2026-12-28 | *Latches & Flip-Flops* | Flip-flops power up random without a reset, so reset every one | True of ASICs and discrete logic. Most FPGAs load a defined value from the bitstream. Also on *Registers & Counters* and *HDL Concepts* | Search summary only, pages not opened: AMD UG949, UG901 | Wrong | Fixed |
| 2026-12-28 | *Latches & Flip-Flops* | Data must be stable for the whole time a latch is open | Only around the closing edge. Before that, changes pass through to the output. The page's own time borrowing depends on this | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Latches & Flip-Flops* | A switch on set and reset inputs will bounce and trigger many times | A changeover switch on an SR latch is the classic debouncer, as the page says earlier. A single contact does bounce | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Latches & Flip-Flops* | A smeared edge in persistence is the signature of metastability | Ordinary jitter looks the same. Metastability shows as rare late edges when triggered on the flip-flop's own clock | [TI SDYA006](https://www.ti.com/lit/an/sdya006/sdya006.pdf); Reasoning | Misleading | Fixed |
| 2026-12-28 | *Registers & Counters* | An asynchronous reset at 9 gives a mod-10 counter with a glitch at 10 | Detecting 9 asynchronously cuts 9 short and gives mod-9. It has to detect 10 | Calculated | Wrong | Fixed |
| 2026-12-28 | *Registers & Counters* | In a binary counter only the MSB has a 50% duty cycle | Every bit does. It is in other moduli that the bits are uneven | Calculated | Wrong | Fixed |
| 2026-12-28 | *Registers & Counters* | Toggling at the half count guarantees 50% for any N | Only for even N. Dividing by 5 gives 40/60 unless both clock edges are used | Calculated | Wrong | Fixed |
| 2026-12-28 | *Registers & Counters* | An LFSR gives a sequence of 2^n − 1 | Only with the right feedback taps. The glossary has it too | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *State Machines* | A default case brings the machine back from an illegal state | Synthesis often removes that logic, because it sees the state as unreachable. It takes the tool's safe state machine option | Search summary only, pages not opened: AMD UG901, Intel Quartus guide | Misleading | Fixed |
| 2026-12-28 | *State Machines* | Conflicting greens are prevented by inspecting the state diagram | Real signal cabinets add a separate conflict monitor in hardware | Search summary only, pages not opened: US Access Board | Misleading | Fixed |
| 2026-12-28 | *State Machines* | Parity can detect and recover from a flipped bit | Parity only detects. Hamming coding can correct | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Clock Domain Crossing* | The write pointer goes to the read domain to detect full, the read pointer to the write domain to detect empty | The other way round. The reader needs to know empty, and the writer needs to know full | [ZipCPU](https://zipcpu.com/blog/2018/07/06/afifo.html); Reasoning | Wrong | Fixed |
| 2026-12-28 | *Clock Domain Crossing* | A synchronizer delays by 2 clock cycles | By one to two, depending on when the input changes | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Clock Domain Crossing* | A Gray-coded value is never corrupted | Only if the bits arrive within one source clock period of each other, which needs its own timing constraint | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Clocks* | A 2 ns setup time with ±0.5 ns of jitter leaves 1.5 ns | Jitter takes from the spare margin, not from the setup time, which stays 2 ns | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Clocks* | The Si5338 is a fan-out buffer | It is a clock generator. The CDCLVP1208 is a buffer | [Si5338 datasheet](https://www.skyworksinc.com/-/media/Skyworks/SL/documents/public/data-sheets/Si5338.pdf), [CDCLVP1208](https://www.ti.com/lit/ds/symlink/cdclvp1208.pdf) | Wrong | Fixed |
| 2026-12-28 | *Clocks* | Duty cycle eats into setup and hold margins | Only where both edges are used, as in DDR. Otherwise the limit is the minimum pulse width | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Clocks* | The width of a blurred edge is the peak-to-peak jitter | That includes the scope's own trigger jitter, and it depends on how far from the trigger one looks | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Clocks* | Crystal oscillators often use a 74HC04 | The unbuffered 74HCU04 is the usual choice. Buffered ones can work but are less stable | [TI SZZA043](https://www.ti.com/lit/an/szza043/szza043.pdf) | Imprecise | Fixed |
| 2026-12-28 | *Timing Constraints* | Setup: t_clk ≥ t_cq + t_logic + t_su + t_skew, with skew positive when the clock arrives later | The skew is subtracted. The page's own f_max formula has it right | [Wikipedia, Clock skew](https://en.wikipedia.org/wiki/Clock_skew) | Wrong | Fixed |
| 2026-12-28 | *Timing Constraints* | For hold, the dangerous skew is a clock arriving earlier at the destination | Later. The formula is right, the description is reversed | [Wikipedia, Clock skew](https://en.wikipedia.org/wiki/Clock_skew) | Wrong | Fixed |
| 2026-12-28 | *Timing Constraints* | A hold violation is not a metastability problem | It can be. *Metastability* and *Latches & Flip-Flops* say so | [Wikipedia, Metastability](https://en.wikipedia.org/wiki/Metastability_(electronics)) | Wrong | Fixed |
| 2026-12-28 | *Timing Constraints* | 74HC gates take 1–10 ns, and are 3–4 times slower at 2 V | 9 ns typical and 18 maximum at 4.5 V. At 2 V it is five times slower | [TI SN74HC00](https://www.ti.com/lit/ds/symlink/sn74hc00.pdf) | Imprecise | Fixed |
| 2026-12-28 | *Timing Constraints* | Slack is required minus arrival time | For setup. For hold it is arrival minus required | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Timing Constraints* | Hot is always the slow corner | On recent processes at low voltage, cold can be slower. Tools check both | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Common Bus Protocols* | At 50 MHz, a 10 cm trace is a significant fraction of a wavelength | About 3%. The edges are what make it a transmission line | Calculated | Wrong | Fixed |
| 2026-12-28 | *Common Bus Protocols* | The receiver deasserts CTS to pause the sender | It deasserts its RTS output, which is wired to the sender's CTS input | [Wikipedia, RS-232](https://en.wikipedia.org/wiki/RS-232) | Wrong | Fixed |
| 2026-12-28 | *Common Bus Protocols* | Unexpected I2C NAKs come from address conflicts | In a conflict both devices answer, so it reads as ACK with bad data. NAK means nobody answered: wrong address, no power, or busy | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Common Bus Protocols* | I2C takes 112+ devices | 112 addresses at most with 7 bits, and capacitance usually limits it sooner | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Parallel vs Serial Interfaces* | An unterminated 50 MHz bus works fine; terminate near 100 MHz | Edge rate and trace length decide, not the clock, as *High-Speed Effects* says | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Parallel vs Serial Interfaces* | USB reaches 20 Gbps, PCIe 64 GT/s, Ethernet 400 Gbps | 80 Gbps, 128 GT/s and 800 Gbps by now | Wikipedia: [USB](https://en.wikipedia.org/wiki/USB), [PCIe](https://en.wikipedia.org/wiki/PCI_Express), [Ethernet](https://en.wikipedia.org/wiki/Ethernet) | Imprecise | Fixed |
| 2026-12-28 | *Parallel vs Serial Interfaces* | DDR5 has a 64-bit bus; PCIe at 32 GT/s needs error correction | A DDR5 module has two separate 32-bit channels. PCIe added error correction at 64 GT/s; below that it detects and resends | Wikipedia: [DDR5](https://en.wikipedia.org/wiki/DDR5_SDRAM), [PCIe](https://en.wikipedia.org/wiki/PCI_Express) | Imprecise | Fixed |
| 2026-12-28 | *FPGAs* | An unused module still consumes LUTs | Logic whose outputs go nowhere is removed. An idle one that is connected does cost LUTs. *HDL Concepts* mentions the removal | Reasoning | Wrong | Fixed |
| 2026-12-28 | *FPGAs* | The MachXO3 is flash-based and radiation tolerant | It is an SRAM fabric that loads itself from on-chip memory | [MachXO3 datasheet](https://www.latticesemi.com/view_document?document_id=50121) | Wrong | Fixed |
| 2026-12-28 | *FPGAs* | An FPGA is electrically equivalent to an ASIC; a Logic Element is also called a CLB; clocks use high-delay global routing | It is functionally equivalent. A CLB holds several logic elements. Clock networks are dedicated and low-skew | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *FPGAs* | Without encryption, anyone with JTAG can read the design | The easier way is to read the external flash. That is enough to clone it, though it does not give the HDL | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *HDL Concepts* | `initial` values have no hardware equivalent except in block RAM | Most FPGAs load initial values into flip-flops too, from the bitstream | Search summary only, pages not opened: AMD UG949, UG901 | Wrong | Fixed |
| 2026-12-28 | *PLDs & CPLDs* | Vivado handles CPLDs | It does not. The old ISE tools do | [Wikipedia, Vivado](https://en.wikipedia.org/wiki/Vivado) | Wrong | Fixed |
| 2026-12-28 | *PLDs & CPLDs* | Altera MAX has up to 2,210 macrocells | That is 2,210 logic elements, about 1,700 equivalent macrocells. 5 V tolerance needs a resistor and clamp diode | Search summary only, pages not opened: Altera MAX II datasheet | Wrong | Fixed |
| 2026-12-28 | *PLDs & CPLDs* | CoolRunner-II is listed as a common family | AMD ended it. Last orders closed in June 2024 | Search summary only, pages not opened: AMD XCN23009 | Misleading | Fixed |
| 2026-12-28 | *PLDs & CPLDs* | CPLDs work the moment the supply reaches its threshold | They need microseconds to milliseconds, as the page's own caveat says | Reasoning | Misleading | Fixed |
| 2026-12-28 | *PLDs & CPLDs* | The 5 ns worst-case delay is the actual delay | It is the maximum. Real parts are faster, which matters for hold | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *High-Speed Effects* | A scope probe adds 5–10 nH | That is a ground spring. The usual clip lead is 100–150 nH | *Ground Connection* | Wrong | Fixed |
| 2026-12-28 | *High-Speed Effects* | The first corner of the spectrum is 1/(π × period) | 1/(π × pulse width), which is twice as high for a square wave | Calculated | Wrong | Fixed |
| 2026-12-28 | *High-Speed Effects* | 10 inches of FR4 loses 3–5 dB at 1 GHz | About 2–3 dB. The 10 GHz figure is right | Calculated | Imprecise | Fixed |
| 2026-12-28 | *High-Speed Effects* | Coax loses least at about 77 Ω; 350 MHz is 19 inches on FR4 | 77 Ω is for air-filled coax, and nearer 50 for solid polyethylene. 17 inches | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Metastability* | At 1 GHz a two-stage synchronizer may fail in months, with under 1 ns to resolve | With the page's own numbers, 0.8 ns gives over 10^20 years. It takes about 0.3 ns to get down to months. Also on *Formula Reference* | Calculated | Wrong | Fixed |
| 2026-12-28 | *Metastability* | Each extra nanosecond cuts the risk 10 to 1000 times | That fits older logic. With the page's own 10 ps, it is a factor of 10^43 | Calculated | Misleading | Fixed |
| 2026-12-28 | *Metastability* | A mid-level input can make the next gate latch up | Latch-up comes from voltages beyond the rails. A mid-level input draws extra current | *Latch-up* in the glossary; Reasoning | Wrong | Fixed |
| 2026-12-28 | *Power Integrity* | Capacitors in parallel add up their mounting inductance | It divides. *Frequency-Dependent Behavior* says so | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Power Integrity* | A 100 nF capacitor can be mounted with 0.1 nH | The capacitor alone has several times that. 0.5 nH is already good and 2 nH is common | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Power Integrity* | A long ground lead makes rails look too clean | Usually it adds ringing that is not there | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Power Integrity* | Closely spaced planes give 50–100 pF per square inch | That is for 10–20 mil spacing. At 4 mil it is about 250 | Calculated | Imprecise | Fixed |

### Embedded Systems Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *CAN & LIN* | LIN at 20 kbps is roughly 1000 times slower than CAN at its maximum | 50 times slower than 1 Mbps, or 400 times slower than an 8 Mbps data phase | Calculated | Wrong | Fixed |
| 2026-12-28 | *CAN & LIN* | The MCP2003 and MCP2004 contain a voltage regulator and can run from the bus pull-up | They only have a pin that switches an external regulator, and they are supplied from the battery | [MCP2003/4 datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/20002230G.pdf) | Wrong | Fixed |
| 2026-12-28 | *CAN & LIN* | The MCP2562 is CAN FD capable | It is rated to 1 Mb/s. The FD part is the MCP2562FD | [MCP2561/2](https://ww1.microchip.com/downloads/en/DeviceDoc/20005167C.pdf) and [MCP2561/2FD](https://ww1.microchip.com/downloads/en/DeviceDoc/20005284A.pdf) datasheets | Wrong | Fixed |
| 2026-12-28 | *CAN & LIN* | The TJA1443 and TJA1463 wake on a specific CAN message | That is partial networking, found in the TJA1145A, TJA1445 and TJA1465. The TJA1443 has an ordinary sleep mode | Search summary only, pages not opened: NXP product pages | Wrong | Fixed |
| 2026-12-28 | *CAN & LIN* | A dominant state held for a set time is a selective wake-up | Any traffic causes that wake-up, in every node. Selective wake-up needs a transceiver that decodes the message | Reasoning | Misleading | Fixed |
| 2026-12-28 | *CAN & LIN* | Up to 16 slaves; LIN 2.2A is the current version | 16 nodes in all, so 15 slaves. The standard is now ISO 17987 | MCP2003/4 datasheet; [Wikipedia, LIN](https://en.wikipedia.org/wiki/Local_Interconnect_Network) | Imprecise | Fixed |
| 2026-12-28 | *CAN & LIN* | Bus-off comes when the error count passes 255; classic nodes that see FD frames head for bus-off | Only the transmit counter causes bus-off. Classic nodes go error-passive, and it is the FD sender whose frames they destroy that heads for bus-off | [Wikipedia, CAN bus](https://en.wikipedia.org/wiki/CAN_bus); Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Bluetooth* | Data Length Extension lets the MTU be negotiated up to 512 bytes | Two different things. It raises the radio packet payload from 27 to 251 bytes. The MTU exchange is separate and older. Both are needed for speed | [Punch Through](https://punchthrough.com/ble-att-mtu-throughput/), [TI BLE guide](https://software-dl.ti.com/lprf/simplelink_cc26x2_latest/docs/ble5stack/ble_user_guide/html/ble-stack-5.x/data-length-extensions.html) | Wrong | Fixed |
| 2026-12-28 | *Bluetooth* | The supervision timeout must exceed (1 + latency) × interval | Twice that | Search summary only, pages not opened: Bluetooth Core 5.1 quoted on the Linux kernel mailing list | Wrong | Fixed |
| 2026-12-28 | *WiFi & Networking* | SmartConfig hides the credentials in packet timing | In packet length | [Espressif ESP-TOUCH guide](https://www.espressif.com/sites/default/files/documentation/esp-touch_user_guide_en.pdf) | Wrong | Fixed |
| 2026-12-28 | *WiFi & Networking* | TCP that times out while UDP works suggests DNS failure | A failed lookup means no connection is tried at all, and UDP by name fails too. The sign is that it works by IP address but not by name | Reasoning | Wrong | Fixed |
| 2026-12-28 | *WiFi & Networking* | A speed or duplex mismatch causes no communication | A speed mismatch does. A duplex mismatch gives a link that works, slowly and with errors | Reasoning | Misleading | Fixed |
| 2026-12-28 | *WiFi & Networking* | The ESP32 has dual "Cortex-level" processors and draws 80–200 mA transmitting | They are Xtensa LX6 cores. Transmit is 180–240 mA, and the maker asks for a 500 mA supply | [ESP32 datasheet](https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf) | Imprecise | Fixed |
| 2026-12-28 | *USB* | The STM32H7 has an integrated high-speed PHY | The STM32H743 needs an external one. The STM32F723 family has it built in | [ST AN4879](https://www.st.com/resource/en/application_note/an4879-introduction-to-usb-hardware-and-pcb-guidelines-using-stm32-mcus-stmicroelectronics.pdf), [STM32H743 datasheet](https://www.st.com/resource/en/datasheet/stm32h743vi.pdf) | Wrong | Fixed |
| 2026-12-28 | *USB* | USB Audio Class 2 needs a driver on Windows | Windows has shipped one since Windows 10 release 1703 | [Microsoft](https://learn.microsoft.com/windows-hardware/drivers/audio/usb-2-0-audio-drivers) | Wrong | Fixed |
| 2026-12-28 | *USB* | A composite device with CDC sets the device class to 0x00 | CDC groups two interfaces, so it needs an association descriptor and class 0xEF, 0x02, 0x01, or Windows does not group them | [Microsoft](https://learn.microsoft.com/windows-hardware/drivers/usbcon/usb-interface-association-descriptor) | Wrong | Fixed |
| 2026-12-28 | *USB* | USB PD goes to 20 V | To 48 V with extended power range, as *Power Source Selection* says | *Power Source Selection* | Imprecise | Fixed |
| 2026-12-28 | *USB* | Suspend matters because hosts disconnect devices that ignore it | The rule behind it is a current limit of 2.5 mA from VBUS | Search summary only, pages not opened: NXP AN5385, USB suspend current ECN | Imprecise | Fixed |
| 2026-12-28 | *I2S* | A format mismatch shifts the audio by one sample | By one bit, which changes the level or distorts badly | Reasoning; *Digital Modulation & Data Encoding* has it right | Wrong | Fixed |
| 2026-12-28 | *I2S* | An inexact bit clock causes clicks and pops, and a scope will show it | A codec following that clock only plays slightly off pitch: 0.1% is under 2 cents. Regular clicks come from two clocks that are not locked together | Calculated | Wrong | Fixed |
| 2026-12-28 | *1-Wire & SMBus* | PMBus is strict about packet error checking | Devices often treat it as optional. The device datasheet decides | Search summary only, pages not opened: TI TPS65400 and TPS53622 documents | Misleading | Fixed |
| 2026-12-28 | *UART* | 9600 baud from 72 MHz is the example of an uneven divisor, 115200 from 48 MHz the clean one | 72 MHz ÷ 9600 is exactly 7500. The other gives 416.67, which rounds to an error of 0.08% | Calculated | Wrong | Fixed |
| 2026-12-28 | *UART* | A 1.5% error might work at 8N1 and fail at 8N2 | A second stop bit adds no sampling error, because the receiver restarts at every start bit. At 1.5% the last sample is only 14% of a bit out | Calculated | Wrong | Fixed |
| 2026-12-28 | *UART* | Most parts have no error interrupt for overrun | STM32 raises one with the receive interrupt, and data is lost until the flag is cleared | [ST RM0090](https://www.st.com/resource/en/reference_manual/dm00031020.pdf) | Misleading | Fixed |
| 2026-12-28 | *UART* | Framing errors mean the wrong stop bit count or parity | The usual cause is the wrong baud rate | *Is the Device ACKing / Responding?*; glossary | Misleading | Fixed |
| 2026-12-28 | *UART* | Nothing about voltage levels | RS-232 levels or a 5 V adapter can destroy a 3.3 V pin | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Watchdogs & Recovery* | Pull resistors and normally-open relays make outputs safe whatever the CPU does | Only while the pin is floating or unpowered. A hung CPU goes on driving the pin. It takes a watchdog and a separate interlock. Stopping a motor is also not always safe, for example with a raised load | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Faults & Exceptions* | In lockup the CPU holds the reset line active | It stops executing until a reset, an NMI or a debugger halt. A watchdog also ends it | [Arm Cortex-M4 user guide](https://documentation-service.arm.com/static/5f2ac76d60a93e65927bbdc5) | Wrong | Fixed |
| 2026-12-28 | *Faults & Exceptions* | A DMA access to a bad address triggers a BusFault | The DMA controller sets its own error flag. The CPU takes no fault. The glossary has it too | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Faults & Exceptions* | Without the MPU configured, MemManage never fires | Running code from an execute-never region fires it, with or without an MPU | [Arm Cortex-M4 user guide](https://documentation-service.arm.com/static/5f2ac76d60a93e65927bbdc5) | Wrong | Fixed |
| 2026-12-28 | *Faults & Exceptions*, *Memory Map*, *Clocks, Reset & Power Modes* | A peripheral with its clock off gives a bus error on most MCUs | It depends on the vendor. On STM32, reads give zero and writes are ignored, as *Startup & Initialization* says | [ST RM0008](https://www.st.com/resource/en/reference_manual/rm0008-stm32f101xx-stm32f102xx-stm32f103xx-stm32f105xx-and-stm32f107xx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf) | Misleading | Fixed |
| 2026-12-28 | *Faults & Exceptions* | Writes to flash fault | Not everywhere. The STM32F4 sets an error flag in the flash controller | [ST RM0090](https://www.st.com/resource/en/reference_manual/dm00031020.pdf) | Misleading | Fixed |
| 2026-12-28 | *Faults & Exceptions* | M3 and above allow unaligned access; M7 has 16 MPU regions; DISDEFWRT makes faults precise | LDM, STM, LDRD and STRD always fault. M7 has 8 or 16. The bit is called DISDEFWBUF, and this is the M3 and M4 manual | [Arm Cortex-M4 user guide](https://documentation-service.arm.com/static/5f2ac76d60a93e65927bbdc5); [Wikipedia, ARM Cortex-M](https://en.wikipedia.org/wiki/ARM_Cortex-M) | Imprecise | Fixed |
| 2026-12-28 | *Power-Up & Reset* | The delay after power-on reset is a few to tens of microseconds | 0.5–3 ms on the STM32F4 and 1–4.5 ms on the F1 | [STM32F407](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf) and [STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf) datasheets | Wrong | Fixed |
| 2026-12-28 | *Power-Up & Reset* | The usual power-up order is VDD, then VDDIO, then VDDA | It varies. The STM32F0 needs VDDA first, and never below VDD | [STM32F051 datasheet](https://www.st.com/resource/en/datasheet/stm32f051c8.pdf) | Misleading | Fixed |
| 2026-12-28 | *Power-Up & Reset* | Reset threshold hysteresis is 100–200 mV | 40 mV for power-on reset and 100 mV for brownout on STM32 | [STM32F407 datasheet](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf) | Imprecise | Fixed |
| 2026-12-28 | *Cortex-M Interrupts and the NVIC* | Load-multiple and divide instructions hold up an interrupt | On M3 the processor interrupts or abandons them, to keep latency low | [Arm Cortex-M3 reference manual](https://documentation-service.arm.com/static/5e8e107f88295d1e18d34714) | Wrong | Fixed |
| 2026-12-28 | *Cortex-M Interrupts and the NVIC* | Priority has 3 or 4 bits, with grouping, and latency is 12 cycles | True for M3 and M4. M0 and M0+ have four levels, no grouping, and take 15–16 cycles | [Arm Cortex-M0+ user guide](https://documentation-service.arm.com/static/5f04abc8dbdee951c1cdc9f7); [Wikipedia, ARM Cortex-M](https://en.wikipedia.org/wiki/ARM_Cortex-M) | Misleading | Fixed |
| 2026-12-28 | *Interrupts* | The example processes the data and then clears the flag | A byte that arrives in between is lost, the very race that *Concurrency* describes. The buffer index also runs past the end | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Interrupts* | `volatile` prevents compiler reordering. Also on *Concurrency & Shared Resources* | Only among volatile accesses. Ordinary ones, such as filling a buffer, can still move across the flag | [GCC manual, Volatiles](https://gcc.gnu.org/onlinedocs/gcc/Volatiles.html) | Wrong | Fixed |
| 2026-12-28 | *Interrupts* | Clear the interrupt flag before returning; wrap shared access in disable and enable | Clear it early, because a late write can cause a second entry. A plain enable also turns interrupts on for a caller that had them off | Search summary only, pages not opened: Keil support article 3928; Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Startup & Initialization* | A bad initial stack pointer faults before the reset handler runs, and must point to the top of SRAM | The handler starts, and the first push faults. Any valid aligned address will do. Bit 0 of the reset vector must be 1, which the page leaves out | [Arm Cortex-M4 user guide](https://documentation-service.arm.com/static/5f2ac76d60a93e65927bbdc5); Reasoning | Wrong | Fixed |
| 2026-12-28 | *Startup & Initialization* | C++ static constructors run in unspecified order | Only between source files. Within one file they run in order | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *State Machines & Event Loops* | The switch example waits for a transmission that nothing starts | It needs the call that the table version has | Reasoning | Wrong | Fixed |
| 2026-12-28 | *State Machines & Event Loops* | `-Wswitch` warns about unhandled states, and always include a default case | A default case turns that warning off. `-Wswitch-enum` keeps it | [GCC manual, warnings](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html) | Misleading | Fixed |
| 2026-12-28 | *State Machines & Event Loops* | An event queue with 32-bit indices needs no locking | Only with a single producer. Two interrupts at different priorities can corrupt it | Reasoning | Misleading | Fixed |
| 2026-12-28 | *State Machines & Event Loops* | Erasing internal flash takes milliseconds | A 128 KB sector on the STM32F4 takes 1–2 seconds, up to 4 | [STM32F407 datasheet](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf) | Imprecise | Fixed |
| 2026-12-28 | *Core Architectures* | RISC-V has no proprietary extensions | The standard sets encodings aside for vendor extensions | [RISC-V manual](https://github.com/riscv/riscv-isa-manual/blob/main/src/unpriv/intro.adoc) | Wrong | Fixed |
| 2026-12-28 | *Core Architectures* | The NVIC is the same on every Cortex-M | M0 and M0+ have four levels and no priority grouping | [Arm Cortex-M0+ user guide](https://documentation-service.arm.com/static/5f04abc8dbdee951c1cdc9f7) | Wrong | Fixed |
| 2026-12-28 | *Core Architectures* | Forgetting `PROGMEM` gives garbage on AVR | That only wastes RAM, because the data is copied there. Garbage comes from reading PROGMEM data without `pgm_read_*`. Newer AVRs need neither | [AVR-LibC](https://avrdudes.github.io/avr-libc/avr-libc-user-manual/pgmspace.html) | Misleading | Fixed |
| 2026-12-28 | *Core Architectures* | Cortex-M cores have separate instruction and data buses | Not M0, M0+ and M23 | [Wikipedia, ARM Cortex-M](https://en.wikipedia.org/wiki/ARM_Cortex-M) | Imprecise | Fixed |
| 2026-12-28 | *Clocks, Reset & Power Modes* | Load capacitors must match the crystal's load capacitance | Each is about twice the load capacitance less stray, because the two are in series | Calculated | Misleading | Fixed |
| 2026-12-28 | *Clocks, Reset & Power Modes* | USB requires a crystal | Some parts trim their internal oscillator from the USB frames, as *USB* says | *USB* | Imprecise | Fixed |
| 2026-12-28 | *CPU Cores & SoC Architecture* | Cortex-A cores run out of order and fetch down both sides of a branch | They follow the predicted side only. The A53 and A55 run in order. The glossary has it too | Wikipedia: [A53](https://en.wikipedia.org/wiki/ARM_Cortex-A53), [A55](https://en.wikipedia.org/wiki/ARM_Cortex-A55); Reasoning | Wrong | Fixed |
| 2026-12-28 | *Device Tree & Hardware Description* | Device tree changes always need a reboot | The Raspberry Pi `dtoverlay` command loads overlays on a live system, where the driver allows it | [Raspberry Pi utils](https://github.com/raspberrypi/utils/tree/master/dtmerge) | Misleading | Fixed |
| 2026-12-28 | *Device Tree & Hardware Description* | `brcm,bcm2711-uart0` is a real compatible string | The kernel's BCM2711 file uses `arm,pl011`, `arm,primecell` | [Linux bcm2711.dtsi](https://github.com/torvalds/linux/blob/master/arch/arm/boot/dts/broadcom/bcm2711.dtsi) | Imprecise | Fixed |
| 2026-12-28 | *MCU vs MPU: Architectural Differences* | If it runs mainline Linux it is an MPU, and an STM32H7 cannot | Mainline Linux supports the STM32H743, without an MMU. The MMU is the better test | [Linux STM32H743 overview](https://docs.kernel.org/arch/arm/stm32/stm32h743-overview.html) | Wrong | Fixed |
| 2026-12-28 | *MMU, Virtual Memory & Address Spaces* | `vm.overcommit_memory=2` makes allocation fail when memory runs out | Without swap the default limit is 50% of RAM, so it fails far too early unless the ratio is raised | [Linux documentation](https://docs.kernel.org/mm/overcommit-accounting.html) | Misleading | Fixed |
| 2026-12-28 | *Single-Board Computers as Systems* | The PRU runs every instruction in one cycle, guaranteed | Reads take longer, and reads from outside the PRU subsystem vary with system load. Also on *Timing, Latency & Determinism* | [TI SPRACE8](https://www.ti.com/lit/an/sprace8a/sprace8a.pdf) | Wrong | Fixed |
| 2026-12-28 | *Single-Board Computers as Systems* | The Pi 5 comes with 4–8 GB, and no Pi offers deterministic I/O | 1–16 GB. The Pi 5 has PIO state machines in its I/O chip | [Wikipedia, Raspberry Pi](https://en.wikipedia.org/wiki/Raspberry_Pi); [piolib](https://github.com/raspberrypi/utils/tree/master/piolib) | Imprecise | Fixed |
| 2026-12-28 | *Timing, Latency & Determinism* | PREEMPT_RT is a patch set, mostly merged | It can be switched on in mainline from Linux 6.12, on arm64 among others | [Linux 6.12 arm64 Kconfig](https://github.com/torvalds/linux/blob/v6.12/arch/arm64/Kconfig), compared with 6.11 | Imprecise | Fixed |
| 2026-12-28 | *Timing, Latency & Determinism* | Raspberry Pi 4 latency figures are given as measurements | Nobody measured them for this notebook, and they have no source | Confirmed by the owner | Misleading | Fixed |
| 2026-12-28 | *Analog Peripherals* | Zero-crossing detection of AC for TRIAC timing, with no warning | Mains must never reach a comparator pin. It takes an isolated detector. A bare divider makes the whole board live | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Analog Peripherals* | A buffered DAC output drives a few milliamps into capacitive loads | The STM32F4 needs at least 5 kΩ and at most 50 pF, well under 1 mA | [STM32F407 datasheet](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf) | Wrong | Fixed |
| 2026-12-28 | *Analog Peripherals* | The capacitor reaches 86% in one time constant | 63% in one. The example is two time constants long, and 12 bits needs about nine | Calculated | Wrong | Fixed |
| 2026-12-28 | *Analog Peripherals* | Too little sample time always reads low | It reads towards the previous channel's voltage, high or low, as the page itself explains | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Analog Peripherals* | Declare DMA buffers `volatile` or invalidate the cache | `volatile` does nothing about the data cache | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Analog Peripherals* | The LM4040 offers 5–50 ppm/°C | 100 ppm/°C maximum in the better grades, 150 in the D grade | [LM4040 datasheet](https://www.ti.com/lit/ds/symlink/lm4040.pdf) | Imprecise | Fixed |
| 2026-12-28 | *GPIO* | An open-drain pin lets a 3.3 V MCU drive a 5 V bus | Only if the pin is 5 V tolerant. That limit follows the supply: VDD + 4 V on the STM32F4, so it is reduced with the power off | [STM32F407 datasheet](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf) | Misleading | Fixed |
| 2026-12-28 | *GPIO* | A 2 kV human-body discharge is a few amps for a few nanoseconds | 1.3 A, falling with a time constant of 150 ns | Calculated; *ESD & Transient Protection* | Wrong | Fixed |
| 2026-12-28 | *Timers & Counters* | 72 MHz gives 1 kHz PWM with 16 bits; every Cortex-M has a SysTick | The lowest without a prescaler is 1.1 kHz. SysTick is optional on M0 and M0+ | Calculated; [Arm Cortex-M0+ user guide](https://documentation-service.arm.com/static/5f04abc8dbdee951c1cdc9f7) | Imprecise | Fixed |
| 2026-12-28 | *RTOS Fundamentals* | Software timer callbacks can use blocking calls | They must never block, because all timers share one task | [FreeRTOS kernel book](https://github.com/FreeRTOS/FreeRTOS-Kernel-Book/blob/main/ch06.md) | Wrong | Fixed |
| 2026-12-28 | *RTOS Fundamentals* | A context switch takes 2–10 µs on an M4; ThreadX is now Azure RTOS | FreeRTOS measured 84 cycles on an M3, which is under 1 µs at 100 MHz. ThreadX is now Eclipse ThreadX. The glossary repeats the time | [FreeRTOS FAQ, archived copy](https://web.archive.org/web/2020/https://www.freertos.org/FAQMem.html); [Eclipse ThreadX](https://github.com/eclipse-threadx/threadx) | Imprecise | Fixed |
| 2026-12-28 | *Concurrency & Shared Resources* | STREX fails if an interrupt touched the same variable | It fails after any interrupt, whatever that touched | [Arm Cortex-M4 user guide](https://documentation-service.arm.com/static/5f2ac76d60a93e65927bbdc5) | Imprecise | Fixed |
| 2026-12-28 | *Build Systems & Toolchains* | A bug that disappears at `-O2` is almost certainly a missing `volatile` | One that appears at `-O2`, as the page says further down | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Build Systems & Toolchains* | The map file ends with total memory use and a list of symbols by size; bloaty reads map files | It has neither. `--print-memory-usage` and `nm --size-sort` give them, and bloaty reads the ELF | [GNU ld manual](https://sourceware.org/binutils/docs/ld/Options.html), [bloaty](https://github.com/google/bloaty) | Wrong | Fixed |
| 2026-12-28 | *Build Systems & Toolchains* | Forgetting `-mthumb` produces code that faults | Only if `-mcpu` is missing too. GCC knows that Cortex-M is Thumb-only | [GCC source](https://github.com/gcc-mirror/gcc/blob/master/gcc/common/config/arm/arm-common.cc) | Misleading | Fixed |
| 2026-12-28 | *Debug Interfaces* | Many boards use a smaller 2x5 1.27 mm header instead of the 10-pin Cortex Debug Connector | They are the same connector. The larger, older one has 20 pins at 2.54 mm | [Arm, Cortex-M debug connectors](https://documentation-service.arm.com/static/5fce6c49e167456a35b36af1) | Wrong | Fixed |
| 2026-12-28 | *Debug Interfaces* | RTT needs a J-Link or a CMSIS-DAP probe that supports it | OpenOCD does RTT itself, so other probes work, ST-Link included | [OpenOCD manual](https://openocd.org/doc/html/General-Commands.html) | Wrong | Fixed |
| 2026-12-28 | *Debug Interfaces* | Extra breakpoints in flash come from remapping to SRAM | Probes such as J-Link do it by rewriting the flash, without a limit on number | [SEGGER](https://www.segger.com/products/debug-probes/j-link/technology/flash-breakpoints/) | Misleading | Fixed |
| 2026-12-28 | *Debug Interfaces* | Firmware that will not run has exceeded the breakpoint limit earlier | What stops it is a breakpoint left set in the debug unit | Search summary only, pages not opened: ST and Nordic forum reports | Misleading | Fixed |
| 2026-12-28 | *Debug Interfaces* | A watchpoint halts at the exact instruction; matching a value is less common | It halts just after, so the culprit is an instruction or more back. The M3 can match a value, in one comparator | [Arm Cortex-M3 reference manual](https://documentation-service.arm.com/static/5e8e107f88295d1e18d34714); Search summary only, pages not opened: Arm forum | Imprecise | Fixed |
| 2026-12-28 | *Observability* | One 50-character line per pass uses nearly half of a 1 ms loop | It takes 4.3 ms, over four times the whole loop | Calculated | Wrong | Fixed |
| 2026-12-28 | *Observability* | 0x40021800 is the RCC register, probably with its clock off | On the STM32F4 it is GPIOG. The RCC needs no clock enable, and STM32 does not fault for this | [ST RM0090](https://www.st.com/resource/en/reference_manual/dm00031020.pdf) | Wrong | Fixed |
| 2026-12-28 | *Observability* | Cortex-M includes the ITM | It is optional on M3, and M0 and M0+ have none. SWO carries no ETM trace, though the glossary says so | [Arm Cortex-M3 reference manual](https://documentation-service.arm.com/static/5e8e107f88295d1e18d34714); Reasoning | Misleading | Fixed |

### Design & Development Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Functional vs Non-Functional Requirements* | 15 mA continuous kills a CR2032 in days | In about 15 hours at best: 225 mAh / 15 mA. A coin cell cannot really supply 15 mA either | Calculated | Wrong | Fixed |
| 2026-12-28 | *Constraints: Size, Power, Cost & Environment* | An 85 °C capacitor is rated for part of its voltage at higher temperatures | Above its rated temperature it has no rating at all, unless the datasheet gives a derating curve | Reasoning | Misleading | Fixed |
| 2026-12-28 | *When Software Beats Hardware* | Firmware configuration offered as the way to cover 120 V and 240 V mains | A wrong setting puts 240 V on a circuit set for 120 V. The power input must survive the full range in hardware, whatever the firmware does | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *When Software Beats Hardware* | A 100 Hz low-pass filter removes power-line noise | 50 and 60 Hz are below 100 Hz and pass straight through | Reasoning | Wrong | Fixed |
| 2026-12-28 | *When Software Beats Hardware* | A digital filter replaces the analog filter outright | An anti-aliasing filter is still needed before the ADC, as the same page says further down | Reasoning | Misleading | Fixed |
| 2026-12-28 | *When Software Beats Hardware* | Software is cheaper at low volume because its NRE is spread across few units | Spreading a one-time cost over few units makes it more expensive per unit. Software wins at low volume only when it saves a board revision or takes little time | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Breadboarding Strategies* | Lists the limits of breadboards without voltage or current | Exposed wire ends and loose contacts make mains on a breadboard a shock and fire hazard. Contacts are thin springs that overheat at a few amps | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Breadboarding Strategies* | Separate analog and digital ground buses mirror good PCB practice | For PCBs, TI advises one low-impedance ground plane with the sections kept apart. Separate buses help on a breadboard because it has no plane | [TI SLYT499](https://www.ti.com/lit/pdf/slyt499) | Misleading | Fixed |
| 2026-12-28 | *Dead-Bug & Manhattan Construction* | Burning off enamel "works but produces fumes"; a bandsaw "makes a mess" | Polyurethane enamel gives off isocyanates, which can cause asthma. Sawn FR4 gives off glass dust. Neither has a precaution | Search summary only, pages not opened: supplier safety data sheet for solderable enamelled wire, and a review of soldering health risks | Unsafe | Fixed |
| 2026-12-28 | *Dead-Bug & Manhattan Construction* | Provides controlled-impedance connections | Point-to-point wires over a plane have no controlled impedance. They are only short and close to ground | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Dead-Bug & Manhattan Construction* | Scope probes are useless at RF, above a few MHz | A 10x probe with a ground spring is useful to its rated bandwidth. Its long ground lead and roughly 10 pF of loading are the problem | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Dev Boards & Modules as POC Tools* | A failed test on an evaluation board is conclusive | It can also come from a wrong setting, a damaged part or a board error, as the page itself says later | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Dev Boards & Modules as POC Tools* | A module provides the FCC and CE certification | The module grant covers its transmitter. The finished product still needs its own authorization as an unintentional radiator | [FCC TCB Workshop, October 2020](https://transition.fcc.gov/oet/ea/presentations/files/oct20/44-Modules.pdf) | Misleading | Fixed |
| 2026-12-28 | *Knowing When the POC Is Done* | 6 mg is "within spec but without much margin" | The requirement two lines above is 5 mg, so 6 mg fails | Same page | Wrong | Fixed |
| 2026-12-28 | *Simulation as Proof of Concept* | Fix convergence with tighter tolerances | Tighter tolerances make convergence harder. Loosen RELTOL, or add series resistance or shunt capacitance | [ngspice manual](https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml) for what RELTOL does; the direction is reasoning | Wrong | Fixed |
| 2026-12-28 | *Structuring Experiments to Get Answers* | The question is THD at 20 kHz, the pass criterion is THD at 1 kHz | The page itself says a test at another frequency is not a valid POC | Same page | Misleading | Fixed |
| 2026-12-28 | *Structuring Experiments to Get Answers* | Use potentiometers for feedback dividers | If the wiper lifts, the regulator output can rise to its input voltage. Fixed resistors should bound the range | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Architecture Documentation* | "1.7 V dropout" for a TLV1117-33 fed from 5 V USB | 1.7 V is the input-output difference. Dropout is about 1.1 V on the older chip, which leaves little when USB sags toward 4.4 V | [TI TLV1117 datasheet](https://www.ti.com/lit/ds/symlink/tlv1117.pdf) | Misleading | Fixed |
| 2026-12-28 | *Avoiding Accidental Complexity* | Termination and careful routing are needless on a 1 MHz SPI bus | Edge rate decides, not clock rate. True for a few centimeters of trace, not for a cable or a fast driver | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Interfaces & Boundaries* | Sending on the rising edge and sampling on the falling edge is a timing mismatch | That is the correct arrangement, and how SPI works. The mismatch is both ends using the same edge | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Interfaces & Boundaries* | TXB0108 as the general 3.3 V to 5 V translator | It handles push-pull signals only. TI sends open-drain buses to its TXS parts | [TI TXB0108 datasheet](https://www.ti.com/lit/ds/symlink/txb0108.pdf) | Misleading | Fixed |
| 2026-12-28 | *Interfaces & Boundaries* | Mixed-voltage I2C needs a translator "with voltage isolation" | A level translator does not isolate. Isolation is a separate function and a separate part | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Interfaces & Boundaries* | ADC analog and digital grounds connect at a single point, as a bridge between two domains | Both pins go to the same low-impedance ground plane, with short leads. The names describe the inside of the chip | [TI SLYT499](https://www.ti.com/lit/pdf/slyt499) | Misleading | Fixed |
| 2026-12-28 | *Partitioning Analog, Digital, Power & RF* | A 50 ohm line that varies by 10% creates reflections that degrade the signal | 10% gives about 26 dB return loss, good enough for most uses, as *Controlled-Impedance Traces* says | Calculated: reflection 0.048 | Misleading | Fixed |
| 2026-12-28 | *Partitioning Analog, Digital, Power & RF* | Routing a 2.4 GHz signal across the board will not work | A 50 ohm line over solid ground works. It costs some loss and invites coupling, so shorter is better | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Upgrade Paths & Extensibility* | Adding an I2C sensor later needs a footprint and a pull-up resistor | The bus already has its pull-ups. A second pair lowers the resistance and may exceed what the devices can sink | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Upgrade Paths & Extensibility* | Pull-up or pull-down resistors cure radiation from expansion headers | They stop unconnected inputs from floating. A driven fast signal still radiates; a series resistor at the source, or an unpopulated link, helps | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Grounding Strategy in Schematics* | Offers a ferrite bead, zero-ohm resistor or inductor as a ground connection without limits | Protective earth must never run through any of them. A fault current would open the part and leave the case live | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Grounding Strategy in Schematics* | A solid ground plane on layer 2, with the domains connected at one point | Both cannot be true. On a solid plane the domains are joined everywhere, and separation comes from placement | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Grounding Strategy in Schematics* | A ferrite bead between AGND and DGND isolates mixed signals | It adds impedance exactly where return current needs a low one. TI says to join both pins to one low-impedance plane | [TI SLYT499](https://www.ti.com/lit/pdf/slyt499), [TI SLYT512](https://www.ti.com/lit/pdf/slyt512) | Misleading | Fixed |
| 2026-12-28 | *Designing for Tolerance & Variation* | A half-voltage divider of 1% resistors varies by 2% (1.617 to 1.683 V) | By 1%: 1.634 to 1.667 V. The two errors only partly add when the resistors are equal | Calculated | Wrong | Fixed |
| 2026-12-28 | *Designing for Tolerance & Variation* | UART listed with USB as needing crystal accuracy in ppm | UART tolerates a few percent in total. USB and clocks are the ppm cases | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Design for Test* | One LED and one resistor per rail, including 1.8 V | A red LED needs about 1.6 to 2.0 V, so a 1.8 V rail cannot drive it reliably. It needs a transistor or a power-good output | [Wikipedia, LED](https://en.wikipedia.org/wiki/Light-emitting_diode) | Wrong | Fixed |
| 2026-12-28 | *Design for Test* | A lit power LED tells whether the rail is good | It lights at the wrong voltage too. *Early Design Reviews* makes the same point | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Design for Test* | A heartbeat LED proves that the main loop is running | Only if the main loop toggles it. A timer interrupt keeps blinking after the main loop hangs | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Design for Test* | A meter on the 100 milliohm sense resistor shows sleep current | 10 µA gives 1 µV, too small for a multimeter | Calculated | Misleading | Fixed |
| 2026-12-28 | *Signal Naming & Documentation Discipline* | KiCad, Altium and Eagle store schematics as text | Altium's native files are binary by default. Eagle support ended on 7 June 2026 | [Wikipedia, Altium Designer](https://en.wikipedia.org/wiki/Altium_Designer), [Wikipedia, EAGLE](https://en.wikipedia.org/wiki/EAGLE_(program)) | Wrong | Fixed |
| 2026-12-28 | *Simulation Before Commitment* | LTspice runs natively only on Windows | There is a native macOS version | [Wikipedia, LTspice](https://en.wikipedia.org/wiki/LTspice) | Wrong | Fixed |
| 2026-12-28 | *Simulation Before Commitment* | AC analysis shows whether a regulator loop has enough phase margin | Not on a switching model, which has no steady operating point. It needs an averaged model or a transient-based loop analysis | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Simulation Before Commitment* | FPGA vendor tools include analog simulation | They simulate logic. Mixed-signal work needs a tool with a SPICE engine | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Simulation Before Commitment* | "Stable with 20 degrees of phase margin" as a good result | 20 degrees rings badly. The usual target is 45 degrees or more | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Simulation Before Commitment* | Convergence failures often mean real design issues | More often the cause is numerical, such as ideal switches, as *Simulation as Proof of Concept* says | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Availability vs Ideal Specs* | Bandwidth can be compromised if the design operates "well below the signal frequency" | Reversed: if the signal is well below the part's bandwidth | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Designing for Substitution* | Any adjustable regulator in the same package can be swapped in | Pinout and reference voltage must match too. A different reference changes the output with the same resistors | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Distributor Realities* | 7-inch reels hold 5,000 0402 resistors | 10,000 is usual for 0402. 5,000 is an 0603 resistor reel | Search summary only, pages not opened: distributor listings for 0402 capacitors; the 0603 figure is general knowledge | Wrong | Fixed |
| 2026-12-28 | *Distributor Realities* | GIDEP is an association that brokers belong to | It is a US government and industry data exchange, which issues counterfeit alerts | Its name; [Wikipedia entry](https://en.wikipedia.org/wiki/Government-Industry_Data_Exchange_Program) opened but nearly empty | Imprecise | Fixed |
| 2026-12-28 | *Parametric Search Pitfalls* | A regulator handles less current because of "the higher dropout voltage" | Because of the larger input-output difference. Dropout is a property of the part | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Second-Source Strategies* | TLV1117 and NCV1117 are 1.117 V LDOs | 1117 is a part number. The reference is 1.25 V, and fixed versions go from 1.5 V up | [TI TLV1117 datasheet](https://www.ti.com/lit/ds/symlink/tlv1117.pdf) | Wrong | Fixed |
| 2026-12-28 | *Second-Source Strategies* | MCP6001 as a stand-in for OPAx340 or AD8601 | It has 1 MHz of bandwidth, several times less than the others, so it suits only slow signals | [Microchip MCP6001 datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/MCP6001-1R-1U-2-4-1-MHz-Low-Power-Op-Amp-DS20001733L.pdf); the others from memory | Misleading | Fixed |
| 2026-12-28 | *Stackups & Materials* | Four layers give effective decoupling between the ground and power planes | A 1 mm core gives only about 25 pF per square inch. Planes 0.1 mm apart are needed; capacitors do the work otherwise | Calculated | Misleading | Fixed |
| 2026-12-28 | *Stackups & Materials* | Inner copper is thinner because it is cooler and needs less cross-section | Outer layers gain copper when the vias are plated. Inner layers have no direct path to air | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Stackups & Materials* | Back-drilling helps when a via is too deep for its diameter | Back-drilling removes unused stubs. Larger holes or blind and buried vias solve the depth | The notebook's own glossary; reasoning | Wrong | Fixed |
| 2026-12-28 | *Thermal Considerations* | Bolting or clipping a heatsink to a TO-220, with no mention of the tab | The tab is usually connected to a pin. The heatsink becomes live or shorts to the case without an insulator | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Thermal Considerations* | Electrolytic life halves for every 10 °C above rated temperature | The rule is that life doubles for every 10 °C below rating. Running above the rating is not allowed | *Thermal Reality* | Misleading | Fixed |
| 2026-12-28 | *Thermal Considerations* | A board can dissipate 5 to 10 mW per square centimeter in still air | That is for a rise of about 5 to 10 °C. A 40 °C rise allows roughly 40 mW | Calculated at 10 W/m²K | Imprecise | Fixed |
| 2026-12-28 | *Thermal Considerations* | An IR camera finds hot spots on inner layers | It sees only the surface. Inner layers need a thermocouple, a sense diode or a resistance measurement | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Thermal Considerations* | Redesign if the junction exceeds its maximum "with comfortable margin" | Redesign if it is not below the maximum with comfortable margin | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Mechanical Constraints* | A 100 mm board grows 0.14 mm over 10 °C | 0.014 mm: 100 mm × 14 ppm × 10. It takes 100 °C to reach 0.14 mm | Calculated | Wrong | Fixed |
| 2026-12-28 | *Design-for-Assembly Awareness* | Passives parallel to the direction of travel tombstone less | More. Perpendicular parts had 8,600 ppm defects against 15,046 ppm, because both ends reflow together. The page says so itself further down | [Circuits Assembly, 0201 tombstoning study](https://circuitsassembly.com/ca/editorial/menu-features/371-magazine-articles/2007-articles/14319-a-study-of-0201s-and-tombstoning-in-pb-free-systems.html?start=3) | Wrong | Fixed |
| 2026-12-28 | *Layout as Part of Design, Not Cleanup* | Radiated heat from a regulator shifts the ADC | Between parts on a board, most heat is conducted through the copper | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Power-First Validation* | Finger test for heat whenever voltages are below 50 V | A shorted part burns skin at once. A low rail is no protection if any part of the board is tied to mains, and the "below 50 V" must hold for every node | *Can I Probe This Safely?*; *Failure Modes & Patterns* | Unsafe | Fixed |
| 2026-12-28 | *Power-First Validation* | A thermal camera shows at once which parts are hot | Shiny metal reads far too cold, so tabs, cans and bare copper look cool | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Power-First Validation* | Put a function generator in series with the supply | Its output is usually earthed and has 50 ohm in series. Supply current through it can damage it. An injection transformer or line injector is needed | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Power-First Validation* | The probe ground lead rings at the switching frequency | It rings at tens to hundreds of MHz, set off by each switching edge | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Safe Smoke Testing* | Leave the board running for 8 to 24 hours and glance at it now and then | An unproven board can catch fire. It needs a current limit, a clear bench and someone nearby, and never a lithium battery left alone | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Safe Smoke Testing* | No protection for the person doing the test | Reversed electrolytic and tantalum capacitors burst or burn. Eye protection, distance and ventilation are missing, and so is what to do with a lithium cell | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Safe Smoke Testing* | A jump in current during ramp-up often means a breakdown voltage was reached | Usually it is a regulator starting, as the page says three lines later. Buck converters also draw more current at low input voltage | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Safe Smoke Testing* | 1.5 to 2 times idle current leaves margin for inrush | The page itself puts inrush at 5 to 10 times idle. The supply will limit briefly, or the board will not start | Same page | Misleading | Fixed |
| 2026-12-28 | *Safe Smoke Testing* | A fuse limits fault current to its rating | A fuse does not limit to its rating, and may need twice that current to open within a second | [Wikipedia, Fuse](https://en.wikipedia.org/wiki/Fuse_(electrical)) | Wrong | Fixed |
| 2026-12-28 | *Safe Smoke Testing* | 2 A is enough to vaporize a thin trace | It heats a 6 mil outer trace by roughly 150 °C and a 10 mil one by 64 °C: damage, but not vapor | Calculated with IPC-2221 | Imprecise | Fixed |
| 2026-12-28 | *Bring-Up Checklists* | Feel every component by hand | Same hazard as the finger test on *Power-First Validation* | *Can I Probe This Safely?* | Unsafe | Fixed |
| 2026-12-28 | *Bring-Up Checklists* | Probe the oscillator to see whether it runs | A 10 pF probe on a crystal pin can stop or shift it. Measure a clock output instead. A crystal pin shows a rough sine, not a clean square wave | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Bring-Up Checklists* | Under 10 ohms on a rail deserves investigation | Core rails of large processors and FPGAs can read a few ohms or less when healthy. Compare with a known good board | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Bring-Up Checklists* | LED strings and MOSFET gate charge read as low resistance | An LED string does not conduct at meter voltage, and a gate is an open circuit. Large capacitors and processor cores do read low | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Assembly Options* | Recommends toaster ovens and skillets with no precautions | Never use one for food again. Ventilate, keep it attended and clear of anything flammable. Adding a controller means mains wiring | Search summary only, pages not opened: Georgia Tech ProtoLab, Protohaven and Make pages | Unsafe | Fixed |
| 2026-12-28 | *Assembly Options* | Tempo Automation as an assembly service | It laid off all but 7 of its staff in July 2023 and was delisted that October | [Evertiq](https://evertiq.com/news/54167), [Wikipedia](https://en.wikipedia.org/wiki/Tempo_Automation) | Wrong | Fixed |
| 2026-12-28 | *Assembly Options* | Brushing no-clean flux with isopropyl alcohol is adequate | Leave no-clean residue alone or remove it completely. Partial cleaning spreads it | [Circuitnet, expert answer](https://www.circuitnet.com/experts/40058.html) | Misleading | Fixed |
| 2026-12-28 | *Environmental Testing* | Heat gun, oven and freezer tests with no precautions | Heating a lithium battery can start a fire, and charging one below freezing damages it. An oven used for this should not cook food | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Environmental Testing* | IEC 61000-4-2 level 2 is 4 kV contact and 8 kV air | Level 2 is 4 kV for both. 8 kV air is level 3 | [Wikipedia, IEC 61000-4-2](https://en.wikipedia.org/wiki/IEC_61000-4-2) | Wrong | Fixed |
| 2026-12-28 | *Feeding Data Back into Design* | A larger brown-out threshold might prevent the reset | A lower one would. Raising it makes the reset come sooner | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Feeding Data Back into Design* | Add 10 pF per cm of trace | About 1 pF per cm, as *Layout & Parasitics* says | Calculated: 1.2 pF/cm for a 50 ohm line | Wrong | Fixed |
| 2026-12-28 | *Margin Testing* | Running the clock slower reveals hold violations | Hold does not depend on clock frequency. Voltage and temperature reveal it | *Timing Constraints* | Wrong | Fixed |
| 2026-12-28 | *Margin Testing* | At 50 °C ambient and 70 °C internal, the margin to an 85 °C rating is 15 degrees | Only if 85 °C is a case or junction rating. Industrial 85 °C is usually ambient, and the junction limit is separate and higher | Reasoning | Misleading | Fixed |
| 2026-12-28 | *BOM Drift* | $0.10 in volume and $2.50 for one, but single prices are 5 to 20 times higher | The example is 25 times | Same page | Imprecise | Fixed |
| 2026-12-28 | *Change Tracking & Rationale* | KiCad has a built-in schematic comparison | The KiCad 10 manual describes only comparing a symbol with its library. Whole-schematic diffs need add-on tools | [KiCad 10 schematic editor manual](https://docs.kicad.org/10.0/en/eeschema/eeschema.html) | Wrong | Fixed |
| 2026-12-28 | *Revision Discipline* | Release checklist: generate outputs, tag, then update the revision history in the schematic | The edit comes after the freeze, so the tag and the outputs miss it. It belongs first | Reasoning | Wrong | Fixed |
| 2026-12-28 | *When to Spin vs Patch* | A 3 cm bodge wire has significant inductance above a few MHz | About 30 nH: 1 ohm at 5 MHz, 20 ohm at 100 MHz. It matters above tens of MHz, or for fast edges and high currents | Calculated | Imprecise | Fixed |
| 2026-12-28 | *Manufacturability Basics* | Acid traps under-etch the copper | They over-etch it: trapped etchant keeps eating and can open a trace | [Siemens](https://blogs.sw.siemens.com/pcbflow/2020/03/16/4-less-obvious-pcb-dfm-violations/) | Wrong | Fixed |
| 2026-12-28 | *Assembly Yield* | Use the largest IPC-7351 pads by default | Nominal is the usual starting point. Oversized pads raise the risk of bridging at fine pitch and of small parts moving | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Cost-Reduction Passes* | Drop I2C pull-ups when the chip has internal ones | Internal pull-ups are about 40 kΩ (25 to 55), too weak for I2C at normal speeds | ST datasheets opened in the Embedded session | Wrong | Fixed |
| 2026-12-28 | *Cost-Reduction Passes* | A TVS is redundant on a rail clamped by a regulator | A linear or buck regulator does not clamp. It cannot absorb a surge pushed into its output | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Documentation Handoff* | A drill origin mismatch offsets every component by 2 mm and stays invisible until assembly | It offsets the holes, not the parts, as the page says earlier. It shows on the bare board | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Serviceability* | Every battery should be user-accessible, coin cells included | Coin cells kill children who swallow them. The compartment must need a tool or two separate actions to open | *Power Source Selection*, with its CPSC source | Unsafe | Fixed |
| 2026-12-28 | *Turning Mistakes into Patterns* | Use X7R or X5R in timing and filter circuits instead of Y5V | They also lose capacitance with DC bias and vary by 15% with temperature. Timing and precision filters need C0G or film | *Capacitors* | Misleading | Fixed |
| 2026-12-28 | *What to Do Differently Next Time* | Derate components by at least 50% | A useful habit for the voltage of tantalum and ceramic capacitors, not a rule for all parts. The right factor depends on the type | Reasoning | Misleading | Fixed |
| 2026-12-28 | *What Failed Quietly* | A shutdown that works 99% of the time is far worse than one that never works | Only if nobody knows it is unreliable. A shutdown known not to work stops the machine from being used | Reasoning | Misleading | Fixed |

### Retro & Legacy Systems Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Aging, Drift, and Failure Modes* | Start by testing the supply electrolytics with an ESR or LCR meter | No instruction to unplug and discharge first. A charged filter capacitor can shock, burn, and destroy the meter | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Aging, Drift, and Failure Modes* | Reform old capacitors by slowly raising the voltage through a resistor | Gives no conditions. A leaky capacitor heats up and can vent. It needs a limited current, a check on leakage and temperature, eye protection, and a discharge afterwards | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Aging, Drift, and Failure Modes* | Paper-in-oil capacitors: replace on sight | No warning that old oil-filled parts may contain PCBs, which were made in the US until 1979 | [EPA on PCBs](https://www.epa.gov/pcbs/learn-about-polychlorinated-biphenyls) | Unsafe | Fixed |
| 2026-12-28 | *Aging, Drift, and Failure Modes* | Film capacitors are generally safe to leave in place | Not old metallized-paper capacitors across the mains, which crack, take in moisture, and can fail with smoke and fire. The replacement must be X or Y rated | Reasoning (well known in repair work; no source opened) | Unsafe | Fixed |
| 2026-12-28 | *Aging, Drift, and Failure Modes* | Lists the semiconductor exceptions without selenium rectifiers | Common in older supplies. A failing one gives off highly toxic hydrogen selenide | [Wikipedia, Selenium rectifier](https://en.wikipedia.org/wiki/Selenium_rectifier) | Unsafe | Fixed |
| 2026-12-28 | *Aging, Drift, and Failure Modes* | Metal film drifts under 0.1% per year, so 1980s parts are still in spec | 0.1% a year for 40 years is 4%, far outside a 1% tolerance. Real drift is much lower, or the parts would not be in spec | Calculated | Misleading | Fixed |
| 2026-12-28 | *Aging, Drift, and Failure Modes* | ESR at 100 kHz is the reliable test for a bad electrolytic | It does not see leakage, and a shorted capacitor reads as a very low, "good" ESR | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Aging, Drift, and Failure Modes* | Carbon composition resistors become noisy as they degrade | They have high excess noise when new. Age makes it worse | [Wikipedia, Resistor](https://en.wikipedia.org/wiki/Resistor) | Imprecise | Fixed |
| 2026-12-28 | *Design Constraints of Earlier Eras* | Before the uA741 of 1968, op-amps were discrete or modular | Monolithic op-amps came first: uA702 (1963), uA709 (1965), LM101 (1967). The 741 needed no external compensation | [Wikipedia, Operational amplifier](https://en.wikipedia.org/wiki/Operational_amplifier) | Wrong | Fixed |
| 2026-12-28 | *Design Constraints of Earlier Eras* | A 40-component discrete circuit has a lower parts count than one with 5 ICs | It has more parts on the board. It has fewer *transistors* | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Discrete-First Design Thinking* | Collector-to-base feedback stage: gain is about −R_C / R_F | R_F is normally much larger than R_C, so that would be a loss. With source resistance R_S the gain is about −R_F / R_S; driven from a low impedance it is about −g_m × (R_C in parallel with R_F) | Calculated | Wrong | Fixed |
| 2026-12-28 | *Discrete-First Design Thinking* | Darlington gain is often 5000–50000 | Power Darlingtons are lower: the TIP120 guarantees 1000 at 3 A. Its base-emitter voltage can reach 2.5 V, not 1.2 V | [ST TIP120 datasheet](https://www.st.com/resource/en/datasheet/tip120.pdf) | Misleading | Fixed |
| 2026-12-28 | *Discrete-First Design Thinking* | Crossover distortion is a known characteristic of Darlington output stages | It comes from too little bias, not from the topology. A Darlington pair needs about four V_BE of bias instead of two | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Discrete-First Design Thinking* | Each coupling capacitor lets bias and signal be analyzed independently on each side | True for bias only. For signals the next stage loads the one before it | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Electrical Assumptions in Legacy Systems* | The correct repair for a hot chassis is a three-prong cord with the chassis bonded to earth | On a transformerless set this shorts one side of the mains to earth, and is only right where a power transformer isolates the circuit. Those sets carry a "Do not ground" warning | [Wikipedia, All American Five](https://en.wikipedia.org/wiki/All_American_Five) | Unsafe | Fixed |
| 2026-12-28 | *Electrical Assumptions in Legacy Systems* | A hot chassis is wired directly to one side of the mains, and only a small capacitor separates it from the mains | Two different designs mixed into one. In a transformerless set there is no capacitor: the chassis *is* one side of the mains. The "death cap" belongs to transformer sets | [Wikipedia, All American Five](https://en.wikipedia.org/wiki/All_American_Five); [Ohio University, GFCI and the AC-DC radio](https://people.ohio.edu/postr/bapix/GFCI_.htm) | Unsafe | Fixed |
| 2026-12-28 | *Electrical Assumptions in Legacy Systems* | Check with a multimeter that the chassis is not live before touching it | One reading is not enough. The result changes with the way the plug is inserted and with the power switch | [Wikipedia, All American Five](https://en.wikipedia.org/wiki/All_American_Five); [Ohio University, GFCI and the AC-DC radio](https://people.ohio.edu/postr/bapix/GFCI_.htm) | Unsafe | Fixed |
| 2026-12-28 | *Electrical Assumptions in Legacy Systems* | Linear regulators were the default until the mid-1990s | Switching supplies were in volume products far earlier, such as the 1977 Apple II. The page never says that their primary side is at mains potential and stores about 170 or 325 V after unplugging | [Wikipedia, Switched-mode power supply](https://en.wikipedia.org/wiki/Switched-mode_power_supply); calculated | Unsafe | Fixed |
| 2026-12-28 | *Electrical Assumptions in Legacy Systems* | A 3.3 V CMOS output driving a TTL input is technically out of spec | It is in spec. 3.3 V logic guarantees at least 2.4 V high, and TTL needs 2.0 V | Reasoning; matches *Logic Families* | Wrong | Fixed |
| 2026-12-28 | *Electrical Assumptions in Legacy Systems* | A 3.3 V CMOS input will tolerate a 5 V TTL output | A TTL output can go above 3.6 V when lightly loaded, and HCT parts or a pull-up reach 5 V. Only a 5 V-tolerant input is safe. The Tips on the same page say so | [ST DS5319, STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf); reasoning | Misleading | Fixed |
| 2026-12-28 | *Legacy Signaling and Interfaces* | Check the voltage and follow lockout/tagout before probing relay logic | Does not say to prove it dead. Contacts are often fed from a different panel, so voltage can remain after the local disconnect is off | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Legacy Signaling and Interfaces* | USB-to-serial adapters (FT232, CP2102, CH340) handle the voltage translation | These chips have logic-level pins. Many cheap adapters bring those out directly, and RS-232 will destroy them. Only an adapter with an RS-232 transceiver will do | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Legacy Signaling and Interfaces* | Loop current below 4 mA means a fault | Transmitters that follow NAMUR NE43 use 3.8–4 mA as a valid under-range. The fault level is 3.6 mA or less | Settled on *Is This Sensor Outputting the Expected Voltage/Current?* | Wrong | Fixed |
| 2026-12-28 | *Legacy Signaling and Interfaces* | 4–20 mA stays accurate regardless of loop resistance | Only while the supply has enough voltage left for the transmitter (loop compliance) | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Legacy Signaling and Interfaces* | 250 Ω gives 1–5 V, which feeds an ADC input | That is too high for a 3.3 V ADC. 150 Ω gives 0.6–3.0 V | Calculated | Misleading | Fixed |
| 2026-12-28 | *Legacy Signaling and Interfaces* | RS-232 was standardized in 1962 | 1960 | [Wikipedia, RS-232](https://en.wikipedia.org/wiki/RS-232) | Wrong | Fixed |
| 2026-12-28 | *Legacy Signaling and Interfaces* | RS-232 levels are ±3 to ±15 V | That is the receiver range. Drivers may reach ±25 V with no load | [Wikipedia, RS-232](https://en.wikipedia.org/wiki/RS-232) | Imprecise | Fixed |
| 2026-12-28 | *Legacy Signaling and Interfaces* | RS-485 supports up to 32 devices, and rejects common-mode noise | The limit is 32 *unit loads*, so 1/8-load parts allow 256. The common-mode range is only −7 to +12 V, so distant nodes still need a ground reference or isolation | [TI SLLA272](https://www.ti.com/lit/an/slla272d/slla272d.pdf) | Misleading | Fixed |
| 2026-12-28 | *Legacy Signaling and Interfaces* | Relay logic is powered by mains voltage: 120 V AC or 24 V DC, neither bench-safe | 24 V DC is not mains. The danger there is the power side of the same contactors, often 208–480 V | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Legacy Signaling and Interfaces* | Legacy interfaces have no protection | RS-232 ports must survive an indefinite short, to ground or to ±25 V | [Wikipedia, RS-232](https://en.wikipedia.org/wiki/RS-232) | Misleading | Fixed |
| 2026-12-28 | *Legacy Tooling Reference* | Always use an isolation transformer on mains equipment: it provides the safety | It does not protect someone who touches two points, an RCD or GFCI will not trip, and clipping on an earthed scope ends the isolation | Settled on *Isolation Transformer* | Unsafe | Fixed |
| 2026-12-28 | *Legacy Tooling Reference* | Curve tracers sweep a device to its breakdown voltage | No warning. A Tektronix 576 puts up to 1500 V on the test terminals | [TekWiki, 576](https://w140.com/tekwiki/wiki/576) | Unsafe | Fixed |
| 2026-12-28 | *Legacy Tooling Reference* | Recommends keeping and servicing CRT oscilloscopes | No warning about the high voltage inside, which stays on the tube after power is off | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Legacy Tooling Reference* | A handheld LCR meter at 100 kHz also gives the capacitance | Not for large electrolytics. 1000 µF is 1.6 mΩ at 100 kHz, hidden by ESR and lead inductance. Measure capacitance at 100 or 120 Hz | Calculated | Wrong | Fixed |
| 2026-12-28 | *Legacy Tooling Reference* | EPROM programming voltage is 12.5 V or 21 V | The 2716 and early 2732 need 25 V. The wrong voltage ruins the chip or fails to program it | [Wikipedia, EPROM](https://en.wikipedia.org/wiki/EPROM) | Misleading | Fixed |
| 2026-12-28 | *Legacy Tooling Reference* | In-circuit ESR is generally reliable | A shorted capacitor, or a good one in parallel, also reads low | Matches *ESR Meter* | Misleading | Fixed |
| 2026-12-28 | *Repair, Substitution, and Reverse Engineering* | Match capacitance, voltage rating, and type when replacing a capacitor | Across the mains it must also be a certified X or Y part. An ordinary film capacitor there is a fire or shock hazard | Matches *Capacitors* | Unsafe | Fixed |
| 2026-12-28 | *Repair, Substitution, and Reverse Engineering* | The only caution in replacing a resistor is the noise of carbon composition | Fusible and flameproof resistors are safety parts: an ordinary one can catch fire. Carbon composition is also chosen to survive surges | [Wikipedia, Resistor](https://en.wikipedia.org/wiki/Resistor); reasoning | Unsafe | Fixed |
| 2026-12-28 | *Repair, Substitution, and Reverse Engineering* | Begin a repair by tracing the power input | Does not say to unplug and discharge. On a mains-powered board this leads straight to the live primary side | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Repair, Substitution, and Reverse Engineering* | Match the thermal characteristics of a power transistor | No mention of the insulating washer (without it the heatsink is live) or of beryllium oxide in some old power and RF parts, whose dust is toxic | [Wikipedia, Beryllium oxide](https://en.wikipedia.org/wiki/Beryllium_oxide); reasoning | Unsafe | Fixed |
| 2026-12-28 | *Repair, Substitution, and Reverse Engineering* | An LM317 immediately reveals the rail voltage | It is adjustable: two resistors set the output. Only 78xx and 79xx carry the voltage in the part number | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Repair, Substitution, and Reverse Engineering* | TO-92 has a standardized pinout | It does not. The 2N3904 is E-B-C and the BC547 is C-B-E, and this page offers both as the same substitute | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Repair, Substitution, and Reverse Engineering* | NOS semiconductors are generally fine if stored properly | Obsolete power transistors and ICs are widely counterfeited, especially through online marketplaces | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Repair, Substitution, and Reverse Engineering* | Film and ceramic capacitors can replace each other for coupling and bypass | A film part is a poor high-frequency bypass, and a high-K ceramic distorts in an audio path | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Why Legacy Systems Matter* | Microwave driver boards and washing machine motor controllers given as everyday repairs | No warning. A microwave oven capacitor can hold a lethal charge of about 2 kV, and motor drives are live at mains potential | Reasoning; [Wikipedia, Microwave oven](https://en.wikipedia.org/wiki/Microwave_oven) for the high-voltage capacitor | Unsafe | Fixed |
| 2026-12-28 | *Why Legacy Systems Matter* | Replacing an HP 8590A spectrum analyzer costs five figures | A new 2.1 GHz analyzer is listed at about $1,400 | [Siglent SSA3000X prices](https://siglentna.com/spectrum-analyzers/ssa3000x-series-spectrum-analyzers/) | Wrong | Fixed |
| 2026-12-28 | *Why Legacy Systems Matter* | An NE5532 is a pair of differential amplifier stages | It is two complete op-amps, each with an input pair, a gain stage, and an output stage | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | Use isolation when there is a safety risk, with modules such as the Murata NME | That family has functional insulation only. A safety barrier needs a part certified for reinforced insulation, on both the signal and the power path | Search summary only, pages not opened: Murata NME1 datasheet | Unsafe | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | Fit 100 Ω + 100 nF across relay contacts | On mains the capacitor must be X rated, and it leaks 4.5 mA at 120 V 60 Hz even with the contact open, so the load is never fully off | Calculated | Unsafe | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | 1 kΩ limits a 12 V fault to 12 mA, within the clamp rating of most parts | The STM32F103 allows 5 mA, and *What Can Kill an MCU?* says 1–10 mA. At 12 V, 1 kΩ passes about 8.4 mA; use 3.3 kΩ or more | Calculated; [ST DS5319, STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf) | Wrong | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | A series resistor and the MCU clamp protect any pin | 5 V-tolerant pins have no clamp to VDD, so the resistor does not limit the voltage. They need an external clamp | [ST DS5319, STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf) | Wrong | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | An open-drain MCU pin with a pull-up to the higher voltage shifts levels up | The pin sees that voltage. Above its rating (12 or 24 V) it is destroyed. It needs an external transistor | [ST DS5319, STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf); reasoning | Wrong | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | Place the TVS after the series resistor, and as close to the connector as possible | These contradict each other. The TVS goes first at the connector, and the resistor between it and the pin | Matches *ESD & Transient Protection* | Wrong | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | BAT54S is a dual common-cathode part | It is two diodes in series, which is what a clamp needs. Common cathode is the BAT54C | [ST BAT54 datasheet](https://www.st.com/resource/en/datasheet/bat54.pdf) | Wrong | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | TXS0102 has trouble with open-drain buses | TI made it for open-drain and push-pull use. The warning belongs to the TXB family | [TI TXS0102 datasheet](https://www.ti.com/lit/ds/symlink/txs0102.pdf) | Wrong | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | RS-485 and Ethernet use a series resistor at the source | RS-485 uses 120 Ω *across* the pair at both ends. A source resistor plus the driver impedance should equal the cable impedance | [TI SLLA272](https://www.ti.com/lit/an/slla272d/slla272d.pdf); reasoning | Wrong | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | A fuse or PTC protects the supply against overvoltage | It only limits current. It needs a clamp after it that makes it trip | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | 250 Ω sense resistor into an ADC; MAX485 listed for modern MCUs | 5 V at full scale is too much for a 3.3 V ADC. The MAX485 is a 5 V part, and its output is too high for a 3.3 V pin that is not 5 V-tolerant | Calculated | Misleading | Fixed |
| 2026-12-28 | *Common Adapter Building Blocks* | Digital isolators do not degrade | They have no LED to wear out, but the insulation has a finite life at its working voltage | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Bench Bring-Up Checklist* | If the voltage between grounds exceeds 1 V, plan for isolation | Tens of volts or more suggests a hot chassis, a lost earth, or mains leakage. That is a shock hazard: stop and find the cause | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Bench Bring-Up Checklist* | Check continuity from the legacy connector to the MCU pin | A transceiver, buffer, or isolator has no DC path through it, so a good circuit fails this check | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Bench Bring-Up Checklist* | A supply current rise with the legacy system off is normal cable charging | Only a brief spike is. A current that stays means the MCU is back-powering the legacy system | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Domain Identification Checklist* | Equipment with a 2-prong plug may float | Its chassis may also be live | [Wikipedia, All American Five](https://en.wikipedia.org/wiki/All_American_Five) | Unsafe | Fixed |
| 2026-12-28 | *Domain Identification Checklist* | A 5 V TTL output may sit at 4.2 V | A TTL high is typically about 3.4 V and only guaranteed to 2.4 V | Matches *Electrical Assumptions*; reasoning | Wrong | Fixed |
| 2026-12-28 | *Domain Identification Checklist* | Backfeeding causes latch-up and damage | It can. Often the chip only starts badly or stays partly powered | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Grounding & Shielding Patterns* | Bond the modern ground to the legacy chassis | First prove that the chassis is earthed and not live. On a hot-chassis set this puts mains on the MCU and the attached PC | [Wikipedia, All American Five](https://en.wikipedia.org/wiki/All_American_Five); reasoning | Unsafe | Fixed |
| 2026-12-28 | *Grounding & Shielding Patterns* | Connect audio cable shields at the source end only | AES48 bonds a balanced cable shield to the chassis at both ends. On an unbalanced cable the shield is the signal return, so lifting it breaks the connection | Settled on *Balanced vs Unbalanced*; reasoning | Wrong | Fixed |
| 2026-12-28 | *Grounding & Shielding Patterns* | A shield bonded at one end becomes an antenna above its quarter-wave frequency | It stops working well before that, from about a tenth of a wavelength | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *What Can Kill an MCU?* | 5 V-tolerant pins fail when unpowered because the clamp to VDD conducts | They have no such clamp. The limit moves with the supply: VDD + 4.0 V on the STM32F103, so 4 V when it is off | [ST DS5319, STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf) | Wrong | Fixed |
| 2026-12-28 | *What Can Kill an MCU?* | A 1–10 kΩ series resistor on every pin is enough | At the low end it is not: −12 V through 1 kΩ is 11.7 mA, over the 5 mA limit. It also does not protect 5 V-tolerant pins from overvoltage | Calculated; [ST DS5319, STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf) | Wrong | Fixed |
| 2026-12-28 | *What Can Kill an MCU?* | A 200 V spike exceeds the MOSFET rating and avalanches it | The avalanche holds the spike near the breakdown voltage, so 200 V only appears with a 200 V part | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | Wire a legacy contact straight between a GPIO and ground | Check first that it is a dry contact. Many carry 24 V DC or 120 V AC from their own circuit | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | 1–5 V suits a 3.3 V MCU with a 5 V-tolerant ADC | No such protection: the ADC tops out at its reference, and 5 V tolerance does not apply in analog mode. Use 150 Ω for 0.6–3.0 V | Calculated; reasoning | Wrong | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | Put an AMC1200 across the 250 Ω sense resistor | Its input range is ±250 mV, and 250 Ω gives 5 V. It needs a shunt of about 10 Ω (40–200 mV) | [TI AMC1200 datasheet](https://www.ti.com/lit/ds/symlink/amc1200.pdf); calculated | Wrong | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | SM712 to protect an RS-232 port | It is built for RS-485 and works from −7 to +12 V, so it would clamp normal RS-232 swings. Use a bidirectional part with a standoff of 15 V or more | [Littelfuse SM712 datasheet](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/138/Datasheet_5F00_SM712_2D00_02HTG_5F00_Littelfuse.pdf) | Wrong | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | IRLML2502 switching a 12–24 V relay | It is a 20 V part | [Infineon IRLML2502 datasheet](https://www.infineon.com/dgdl/Infineon-IRLML2502-DataSheet-v01_01-EN.pdf) | Wrong | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | USB adapters give ±5 V instead of the ±12 V of a MAX3232 | The MAX3232 itself guarantees only ±5 V (±5.4 V typical). Both exceed the ±3 V receiver threshold | [TI MAX3232 datasheet](https://www.ti.com/lit/ds/symlink/max3232.pdf) | Wrong | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | Legacy equipment expects a 600 Ω or high-impedance output | That is its *input* impedance. A 1 kΩ source loses 8.5 dB into 600 Ω | Calculated | Wrong | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | Any reading below 4 mA is a fault | Flag at 3.6 mA or less; 3.8–4 mA is valid under-range | Settled on *Is This Sensor Outputting the Expected Voltage/Current?* | Wrong | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | 1 kΩ base resistor for a relay driver | From 3.3 V it gives 2.6 mA, enough to saturate at about 26 mA. Relay coils draw 50–150 mA | Calculated | Misleading | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | A Schottky clamp is enough for a guitar amp output | The amplifier would destroy the clamp. It needs a divider or series resistor first, and many outputs are bridged, with no grounded side | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | DTE sends on pin 3 and receives on pin 2; a USB adapter (FTDI, CP2102) replaces the MAX3232 | On DB-25 the pins are the other way round. The adapter must have RS-232 levels, not logic levels | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Worked Mini-Patterns* | A 10 kΩ pull-up reads a legacy relay contact | That is 0.33 mA at 3.3 V. Contacts made for power loads need more current and voltage to break through surface oxide | Calculated | Misleading | Fixed |
| 2026-12-28 | *Testing & Troubleshooting* | High voltage named as a concern for tube equipment only | Solid-state equipment has it too: mains primaries, 170–325 V in switching supplies, and CRT circuits | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Common Fault Signatures by Technology* | Carbon composition resistors generate more thermal noise than metal film | Thermal noise depends only on resistance and temperature. What they add is *excess* noise | [Wikipedia, Resistor](https://en.wikipedia.org/wiki/Resistor) | Wrong | Fixed |
| 2026-12-28 | *Common Fault Signatures by Technology* | Remove a socketed IC and check the output; reseat ICs first | No instruction to switch off first. Pulling an IC with power on can destroy it and its neighbors | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Diagnostic Workflow Without Documentation* | Measure every distinct voltage on an unknown board | Find the mains side first and stay off it. An earthed scope clipped there is a direct short | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Diagnostic Workflow Without Documentation* | An LM317 immediately reveals the regulated voltage | It is adjustable: two resistors set the output | Reasoning | Wrong | Fixed |
| 2026-12-28 | *In-Circuit vs. Out-of-Circuit Testing* | Measure ESR and resistance in circuit | No instruction to switch off and discharge the capacitors first | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *In-Circuit vs. Out-of-Circuit Testing* | In-circuit ESR is reliable | A shorted capacitor, or a good one in parallel, reads as a good low ESR | Matches *ESR Meter* | Misleading | Fixed |
| 2026-12-28 | *In-Circuit vs. Out-of-Circuit Testing* | A very low diode-test reading means a shorted device | A transformer winding or low-value resistor across the junction reads the same. Lift a lead before condemning it | Reasoning | Misleading | Fixed |
| 2026-12-28 | *In-Circuit vs. Out-of-Circuit Testing* | A wildly wrong resistance reading means something is shorted | Only if it is low. Parallel paths cannot raise a reading, so one that is *higher* than marked means that the resistor itself is bad | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Safe Power-Up Procedures* | Touch power semiconductors to feel for heat at each variac step | The equipment is live at mains level. Use an infrared thermometer, or switch off and discharge first | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Safe Power-Up Procedures* | Always use an isolation transformer for safety | It does not protect someone who touches two points, and an earthed scope ends the isolation | Settled on *Isolation Transformer* | Unsafe | Fixed |
| 2026-12-28 | *Safe Power-Up Procedures* | A dim bulb tester costs almost nothing to build | No warning that it gives no isolation, that all of it is at mains voltage, or that it needs an incandescent bulb | Matches *Dim Bulb Tester* | Unsafe | Fixed |
| 2026-12-28 | *Safe Power-Up Procedures* | Inspect the board before applying power | No instruction to check for stored charge before inspection, or to discharge after each power-up | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Safe Power-Up Procedures* | Raise the voltage slowly with a variac | Wrong for switching supplies: they draw *more* current as the input falls and may fail or not start | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Signal Tracing* | Follow the signal with an oscilloscope to the output stage | The scope ground clip shorts a hot chassis to earth, and shorts one side of a bridged output | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Signal Tracing* | For transmitters and two-way radios, inject a signal at the antenna input | Keying the transmitter would feed its power into the generator. Do this on receivers only, with transmit disabled | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Signal Tracing* | Half-split finds the fault in log2(N) steps | Only for one fault in a straight chain. Inside a feedback loop every stage looks wrong | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Thermal & Intermittent Faults* | Freeze spray on a powered board | Some freeze sprays are highly flammable, and all can cause frostbite | [Wikipedia, Freeze spray](https://en.wikipedia.org/wiki/Freeze_spray) | Unsafe | Fixed |
| 2026-12-28 | *Thermal & Intermittent Faults* | Flex the board by hand while it is powered | Needs an insulated tool, and hands off any board with mains or high voltage | Reasoning | Unsafe | Fixed |

### Architecture & Abstraction Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Primitives, Blocks, Subsystems, Devices, Systems* | Supply sequencing on a multi-rail board given as a system-level question | A single board is a device by the definition on this page, and *Sequencing, Bring-Up, and Reset Domains* treats sequencing as device-level | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Why Abstractions Exist (and When They Break)* | Abstractions break gradually, not all at once | Many break abruptly: thermal shutdown, undervoltage lockout, latch-up, or a missed timing edge | Reasoning | Misleading | Fixed |
| 2026-12-28 | *From Subsystem to Device* | Split planes listed as a normal ground strategy | For most mixed-signal boards one solid plane is better | Matches *Grounding Strategy in Schematics* and *Partitioning* | Misleading | Fixed |
| 2026-12-28 | *Interfaces Between Layers* | A clock arrives before the data it accompanies | The other way round: data must be stable before the clock edge that captures it | Reasoning; matches setup time on the same page | Wrong | Fixed |
| 2026-12-28 | *Interfaces Between Layers* | Reflections occur when driver output and receiver input impedances do not match the line | Matching at one end is enough. Most receivers are high impedance on purpose | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Downward Failure Propagation* | Over-clocking a peripheral can cause latch-up | Over-clocking causes errors and heat. Latch-up needs a voltage beyond the rails, or injected current | [Wikipedia, Latch-up](https://en.wikipedia.org/wiki/Latch-up) | Wrong | Fixed |
| 2026-12-28 | *Downward Failure Propagation* | After a brief power cut, parasitic thyristors re-trigger more easily | They keep no state once the supply is really off. The risks are a supply that never fell far enough to release the latch, and hidden damage from the overcurrent | [Wikipedia, Latch-up](https://en.wikipedia.org/wiki/Latch-up); reasoning | Wrong | Fixed |
| 2026-12-28 | *How Internal Behavior Leaks Out of ICs* | At low frequency the supply impedance is set by capacitor ESR and plane resistance | The regulator control loop sets it. Capacitors take over above the loop bandwidth | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Misdiagnosis from Reasoning at the Wrong Layer* | More capacitance always reduces noise somewhat | It can add an anti-resonance or make a regulator unstable, which is the point of the example that opens this page | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Upward Failure Propagation* | A drifted reference is compensated by the regulator loop | The loop makes the output follow the reference, so the error passes straight through. It corrects errors in the pass element, not in the reference or the feedback divider | Calculated | Wrong | Fixed |
| 2026-12-28 | *Upward Failure Propagation* | 2% resistor drift becomes 0.5% error, attenuated by loop gain | True only for a part inside the forward path. In the feedback divider, 2% can give up to 2% at the output | Calculated | Misleading | Fixed |
| 2026-12-28 | *Cross-Subsystem Interactions* | Crystal oscillators drift 1–10 ppm/°C | At that rate, 85 °C gives 85–850 ppm. Common crystals stay within tens of ppm over their whole range, and the curve is not linear | Calculated; [Wikipedia, Crystal oscillator](https://en.wikipedia.org/wiki/Crystal_oscillator) | Wrong | Fixed |
| 2026-12-28 | *Cross-Subsystem Interactions* | Separate ground regions with a single-point connection minimize ground coupling | Contradicts the caveat on the same page. A solid plane with separated placement is the better default | Matches *Grounding Strategy in Schematics* | Misleading | Fixed |
| 2026-12-28 | *Cross-Subsystem Interactions* | With local decoupling the shared rail carries only DC | Local capacitors supply only the fast part. Slower load steps still come down the shared rail | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Sequencing, Bring-Up, and Reset Domains* | A floating output can make a downstream device operate erratically | If it drives a motor, heater, or relay, this can start it at power-up. The page gives no remedy: a pull resistor that holds the safe state | Reasoning | Unsafe | Fixed |
| 2026-12-28 | *Sequencing, Bring-Up, and Reset Domains* | Rails must come up core first, then I/O | It depends on the part. Some need the opposite order and many accept any. The datasheet decides | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Sequencing, Bring-Up, and Reset Domains* | Bring the analog supply up before the digital one | Can break a rating. The STM32F103 allows at most 300 mV between VDD and VDDA, during power-up too | [ST DS5319, STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf) | Misleading | Fixed |
| 2026-12-28 | *Sequencing, Bring-Up, and Reset Domains* | Handle an unexpected early interrupt by ignoring it | An interrupt whose source is not cleared fires again at once and locks up the processor. Clear it or mask it | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Sequencing, Bring-Up, and Reset Domains* | A reset does not clear charge trapped in ESD protection structures | ESD structures do not store state like that. What a reset cannot clear is latch-up | [Wikipedia, Latch-up](https://en.wikipedia.org/wiki/Latch-up) | Wrong | Fixed |
| 2026-12-28 | *"Works Alone" vs "Works Integrated"* | A lab supply has near-zero impedance over a wide frequency range and does not droop | Its leads alone, at about 1 µH, are 0.6 Ω at 100 kHz and 6 Ω at 1 MHz. A regulator on the board with local capacitors is usually better at high frequency. The bench advantage is the lack of other loads | Calculated | Wrong | Fixed |
| 2026-12-28 | *"Works Alone" vs "Works Integrated"* | Cable impedance changes with frequency and termination | The impedance seen *at the input* does. The characteristic impedance is nearly constant | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Environmental and Human Inputs* | Load dump happens when a large inductive load is disconnected | It is the battery being disconnected while the alternator charges it. The surge can reach about 120 V | [Wikipedia, Load dump](https://en.wikipedia.org/wiki/Load_dump); matches *Automotive Power Domain* | Wrong | Fixed |
| 2026-12-28 | *Environmental and Human Inputs* | "Dielectric absorption" used for moisture in the board material | That term means a capacitor recovering charge after discharge. The effect described is moisture absorption | Matches the glossary | Imprecise | Fixed |
| 2026-12-28 | *Environmental and Human Inputs* | Conformal coating reduces cooling and may cause overheating | A thin coating hardly matters. Potting and sealed enclosures are what change the cooling | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Observability Limits at System Scale* | Connecting an instrument creates a ground loop that corrupts the measurement | It can also cause a short or a shock: an earthed scope clip on a mains-referenced or floating point carries fault current. Opening a mains-powered enclosure needs its own precautions | Settled on *Isolation Transformer* | Unsafe | Fixed |
| 2026-12-28 | *Observability Limits at System Scale* | Clamp a current probe on the main power cable | Around the whole cable it reads zero, because the two currents cancel. It must go around one conductor | [Wikipedia, Current clamp](https://en.wikipedia.org/wiki/Current_clamp) | Misleading | Fixed |
| 2026-12-28 | *Systems as Coordination Problems* | A 5 V CMOS input threshold of 2.5 V may be close to or above the 3.3 V output level | 2.5 V is below 3.3 V. The problem is the guaranteed input-high level, about 3.5 V | Calculated; matches *Logic Families* | Wrong | Fixed |
| 2026-12-28 | *Systems as Coordination Problems* | An intermittent failure usually has a timing race at its root | Just as often a cracked joint, a connector, or temperature, as *Healthy vs Broken at Each Layer* says | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Why Bench-Stable Designs Fail in Systems* | A lab supply has milliohm impedance across a wide frequency range, and the system path makes it 10 to 100 times worse | Only inside its loop bandwidth. The leads dominate above that, and local capacitors on a board usually do better | Calculated | Wrong | Fixed |
| 2026-12-28 | *Why Bench-Stable Designs Fail in Systems* | CMOS delay increases about 0.3% per °C, so margins shrink when hot | True of older logic. In low-voltage modern processes delay can grow when *cold*, and hold time is at risk when parts are fast. Test both ends | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Energy, Information, Time, and Control* | Intermittent failures that depend on conditions are almost always timing-related | Cracked joints, connectors, leakage, and thermal faults are just as common | Matches *Healthy vs Broken at Each Layer* | Misleading | Fixed |
| 2026-12-28 | *Energy, Information, Time, and Control* | A sensor converts physical energy into electrical energy | Only some do, such as thermocouples and photodiodes. Thermistors and strain gauges change a resistance and need power | Reasoning | Imprecise | Fixed |
| 2026-12-28 | *Healthy vs Broken at Each Layer* | Oscillation needs loop gain above one and 180° of phase shift | 180° *on top of* the inversion of negative feedback: 360° in total | Matches the glossary | Imprecise | Fixed |
| 2026-12-28 | *Designing for Debuggability* | Separate analog and digital ground regions joined at one point | Splitting the plane to make it measurable often causes the noise. Put ground test points on a solid plane instead | Matches *Grounding Strategy in Schematics* | Misleading | Fixed |
| 2026-12-28 | *Designing for Debuggability* | Zero-ohm resistors and solder jumpers disconnect a circuit without soldering | Both need a soldering iron. What they avoid is cutting traces | Reasoning | Wrong | Fixed |
| 2026-12-28 | *Designing for Debuggability* | Test points on the bottom side are functionally useless | Production test fixtures normally probe the bottom. It depends on who needs them | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Designing for Debuggability* | Inner-layer signals can only be probed destructively | A through via brings them to the surface, unless it is covered with solder mask. Blind and buried vias are the real problem | Reasoning | Misleading | Fixed |
| 2026-12-28 | *What Can and Can't Be Treated as a Black Box* | An op-amp works as specified while its common-mode input is within the supply rails | Many need headroom. The TL072 input must stay at least 1.5 V above the negative rail | [TI TL072 datasheet](https://www.ti.com/lit/ds/symlink/tl072.pdf) | Wrong | Fixed |
| 2026-12-28 | *What Can and Can't Be Treated as a Black Box* | Operating at absolute maximum guarantees no permanent damage | Long exposure at the limit can still harm reliability, and most datasheets say so | Reasoning | Misleading | Fixed |
| 2026-12-28 | *Collapsed Subsystems* | The whole specification of a fixed LDO is determined by the silicon | Its stability depends on the output capacitor, as the next page explains | Matches *Why External Components Still Matter* | Misleading | Fixed |
| 2026-12-28 | *ICs Are Not an Abstraction Level* | A single MOSFET in SOT-23 is an IC in the manufacturing sense | It is a discrete semiconductor. An IC has several interconnected elements on the die | Reasoning | Wrong | Fixed |

### Outside the Pilot Pages

Found while searching for repeats or settling a lead. Not counted in the pilot rate.

| Page | Problem | Severity | Status |
|------|---------|----------|--------|
| *Bench Tooling*, glossary | Isolation transformer: same omission, that a scope clip earths the circuit again | Unsafe | Fixed |
| *Decoupling at RF* | Same capacitor SRF error, in a table and four sentences. The page's own ESL figure (0.3–1.0 nH) contradicts it | Wrong | Fixed |
| *RF Connectors and Transitions* | RG-174 loss at 2.4 GHz given as 1.1 dB/m, which is the 1 GHz figure; about 1.6 dB/m | Wrong | Fixed |
| *Operating Regions* (lead) | Says both transistors are slightly off in Class AB. That is Class B | Wrong | Fixed |
| *Measurement and Perception* (lead) | A filter does not hide the harmonics at 1 kHz: twenty fit below 20 kHz. Loop gain is higher at 1 kHz, so there is less distortion to see | Wrong | Fixed |
| *Is My Instrument Rated* | "The CAT category matters more than the voltage number." Both must be met. Missed in the pilot, found again on the DMM page | Unsafe | Fixed |
| *ESD & Transients* | Never says not to wear a wrist strap around exposed high voltage. The [ESD Association](https://www.esda.org/esd-overview/esd-fundamentals/part-3-basic-esd-control-procedures-and-materials/) sets the limit at 250 V. Open since the pilot | Unsafe | Fixed |
| *Cables as Components*, *Coax, Twisted Pair, Microstrip, Stripline* | Coax loss tables: RG-174 at 1 GHz is 33 dB per 100 m, but the datasheet gives 32 dB per 100 **feet**. The other rows look mislabeled the same way, about 3.3 times too low | Wrong | Fixed |
| *Watchdogs & Recovery* (Embedded) | "A crashed MCU cannot leave the heater on." The pin can freeze high, an SSR usually fails shorted, and contacts weld. A heater needs its own thermal cutout | Unsafe | Fixed |
| Glossary, *Impedance matching* | Called critical in audio. Same point as on *Thévenin & Norton* | Misleading | Fixed |
| *Antenna Tuning & Trimming* (Radio & RF) | Dipole length 142.5/f given as "each arm"; it is the whole antenna. Same as on *Formula Reference* | Wrong | Fixed |
| *Clocking & Jitter* (Audio) | Every figure in the jitter table is about 8 dB too low, and the clock limits are 8 times too loose: 130 ps for 96 dB and 0.5 ps for 144 dB, not 1 ns and 4 ps | Wrong | Fixed |
| *Partitioning* (Design) | The switching loop to keep small is said to include the inductor. Same as on *Switching Regulators* | Wrong | Fixed |
| *Noise & Signal Quality* (Audio) | A-weighted SNR is "always" higher. Same as on *Measurement & Perception* | Imprecise | Fixed |
| *Formula Reference* (Appendix) | Even harmonics warm, odd ones harsh. Same as on *Measurement & Perception* | Misleading | Fixed |
| Glossary: *DNL*, *R-2R ladder*, *Even harmonics*, *Odd harmonics* | Same errors as on the Audio pages | Wrong | Fixed |
| *Power Integrity* (Digital) | A 6-inch probe ground lead has about 10 nH. It is about 150 nH, as on *Ground Connection* | Wrong | Fixed |
| *Formula Reference* | A synchronizer at 1 GHz may last only months. That takes about 0.3 ns to resolve, not the 1 ns period | Wrong | Fixed |
| Glossary: *f_knee* | "The frequency below which" the spectrum is negligible. It is above | Wrong | Fixed |
| Glossary: *LFSR* | Length 2^n − 1 without saying it takes the right feedback taps | Imprecise | Fixed |
| Glossary: *APT* | Says NOAA satellites still send it. The last was shut down in August 2025 | Wrong | Fixed |
| *Grounding and Shielding* (Retro) | Says to connect audio shields at the source end only. AES48 bonds both ends to the chassis; see *Balanced vs Unbalanced* | Misleading | Fixed |
| *Voltage Dividers & Loading* | Gives 100 pF as a typical ADC input. A microcontroller's is about 4 pF ([STM32F407](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf)) to 15 pF; 100 pF is a cable | Wrong | Fixed |
| Glossary: *BusFault*, *Bus-off*, *Context switching*, *Cortex-A*, *PREEMPT_RT*, *PRU*, *SWO* | Repeated errors found on the Embedded pages | Wrong | Fixed |
| *Power Source Selection* | Says USB-C without negotiation gives 5 V only. A USB-C source gives nothing until it sees a 5.1 kΩ resistor on each CC pin, and the CC voltage sets the allowed current ([DigiKey forum](https://forum.digikey.com/t/simple-way-to-use-usb-type-c-to-get-5v-at-up-to-3a-15w/7016)) | Misleading | Fixed |
| *Bench Tooling* | Toaster oven and hot plate reflow with no precautions, as on *Assembly Options* | Unsafe | Fixed |
| Glossary: *Acid trap* | Says trapped etchant under-etches the copper. It over-etches, as on *Manufacturability Basics* | Wrong | Fixed |
| Glossary: *Hot chassis*, *Death cap* | Describe a hot chassis as separated from the mains by a capacitor. In a transformerless set the chassis is connected directly; the death cap belongs to transformer sets ([Wikipedia, All American Five](https://en.wikipedia.org/wiki/All_American_Five)) | Unsafe | Fixed |
| Glossary: *DTE* | Pins 3 and 2 are right for DB-9 only. On DB-25 they are swapped | Misleading | Fixed |
| *Antenna Tuning Experiments* | Three tables of invented results shown as real: "Experimental data", "Actual (First Build)", and a commercial antenna comparison. Confirmed on 2026-12-28 that nothing in the notebook has been measured yet. The height table is now calculated, and the other two are labeled as examples | Wrong | Fixed |
| *Enclosure Effects on RF Systems* | Invented before and after figures shown as measurements, and advice "based on accumulated experience" | Misleading | Fixed |
| *RF Mistakes & Postmortems* | Six invented failures, with measured values, introduced as "not hypothetical scenarios" | Wrong | Fixed |
| *Lessons for Real Builds* | Says that every rule comes "from real builds and real frustrations". Title changed from *Lessons Learned from Real Builds* | Misleading | Fixed |
| *Practical RF Projects & Case Studies*, *SDR-Based Experiments* | Describe their pages as "actual RF builds", "real before-and-after data", and "discovered through experiments" | Misleading | Fixed |
| *Ground Planes & Counterpoise*, *Power-Up & Reset*, *Cortex-M Interrupts and the NVIC* | First-person claims of measurements that were not made: a USB cable shifting an antenna, supply ramps and startup times, and interrupt jitter | Misleading | Fixed |
| *Formula Reference* | Inline math showed as raw text in 71 places, and one display formula was broken. Hugo removed the backslashes before KaTeX ran. Fixed for the whole site in `hugo.toml`, which also restores percent signs in formulas on four audio pages | Wrong | Fixed |
| Whole notebook except the preface | First-person claims of experience, and invented stories headed as real examples. Reworded on 41 pages. Quoted speech and page titles that ask the reader's question were kept | Misleading | Fixed |

### Open

Left as they are, because no source could be opened or the choice is the owner's.

- **RF exposure and RF burns** — *Antenna Height & Placement Effects* and *Antenna Tuning & Trimming* now carry a short warning. There is still no page on it; someone has to decide what to write.
- **CRT anode listed under "100V–800V+"** (*Voltage & Energy Domain*) — believed to be tens of kilovolts, beyond any ordinary meter. No source opened. **Safety question for the engineer review.**
- **CAT I and scope probes** (*Is My Instrument Rated*) — whether CAT I still exists in current IEC 61010, and whether common 10× probes are CAT I or CAT II.
- **"Never charge unattended without a protection circuit"** (*Power Source Selection*) — implies that unattended charging is fine with one.
- **Slow ramp on switching supplies** (*Variac*) — they draw more current at low voltage. Is a slow bring-up harmful?
- **"Self-oscillating ... sigma-delta"** (*Class D Switching*, *Lessons and Canonical Structure*) — sigma-delta modulators are normally clocked. The Analog Devices article would not load.
- **MAX17710 as a power-path IC** (*Power Source Selection*), **piezo injector voltage** (*Automotive*), **supercapacitor ESR against batteries** (*Energy Over Time*), **74AC edge rates** (*Logic Families*), **inductor Q at 100 and 900 MHz, and ferrite multilayer SRF** (*RF Capacitors & Inductors*), **regulated amplifier supplies** (*The Complete Linear Architecture*).

Added by the Measurement & Test session:

- **Processor core rails that look shorted** (*Short Between Nets*) — the page calls 0–1 Ω a hard short. Search results say healthy CPU and GPU core rails often read below 1 Ω, but no source would open.
- **Channel skew of 1–2 ns** (*Oscilloscope*) and **trigger jitter of 1–5 ps** (*Jitter*) — the first looks high and the second looks low for ordinary bench scopes. No datasheet opened gives either figure.
- **Cheap differential probes with 30–40 dB CMRR** (*Probe Selection*) — looks pessimistic at low frequency.
- **ESR tables** (*ESR, Leakage & Gain*, *ESR Meter*) — checked against one low-impedance series only. General-purpose parts need a second datasheet.
- **CAT I on scope probes** — *Probe Selection* no longer names a category. *Is My Instrument Rated* still does.

Added by the Debugging session:

- **Bare ferrite reads low on an IR thermometer** (*Diagnosing Magnetics*) — ferrite is a dark ceramic, so its emissivity may be high. No source opened.
- **Gigabit loopback plugs** (*Loopback Plugs*) — four-pair plugs are sold, so "doesn't work the same way" may be too strong. No wiring diagram opened.
- **Solid-state amplifiers that are unsafe unloaded** (*Amplifier Dummy Load*) — no example found.

Added by the Fundamentals session:

- **Relay contact minimum load on other types** (*Relays*) — the figure comes from one relay's datasheet.
- **No snubber needed for resistive loads** (*Thyristors*) — wiring inductance may still need one.

Added by the Analog session:

- **Op-amp capacitive load limit of about 100 pF** (*Op-Amps*) — a common figure; no datasheet opened.

Added by the Audio session:

- **A 1 GS/s oscilloscope measures jitter "down to about 1 ns"** (*Clocking & Jitter*) — interpolation should do better, but how much depends on the scope. No source opened.
- **Networked audio adds 1–10 ms** (*Latency & Throughput*) — Dante can be set lower. The manufacturer's page gave nothing usable.

Added by the Radio session:

- **Monopole impedance on a small ground plane or a few radials** (*Ground Planes & Counterpoise*, *Antenna Tuning Experiments*) — both give 40–50 Ω. Flat quarter-wave radials are often said to give about 20–25 Ω, which is why they are bent down. No source opened gives the figure.
- **DDR4 and PCIe held to VSWR 1.3:1** (*Reflections, Standing Waves & VSWR*) — no source found.
- **ADL5544 and QPA9419 figures** (*RF Amplifiers & Gain Blocks*) — the datasheets would not download.
- **SMA power rating** (*RF Connectors & Transitions*) — sources disagree, from about 1 W to 100 W at microwave frequencies. The page now gives one and says to check.

Added by the Digital session:

- **LUT delay** (*FPGAs*, *Timing Constraints*) — one page says 0.3–1 ns, the other 10–100 ps for FPGA and ASIC logic together. A datasheet table would settle it; none could be opened.
- **MTBF targets** (*Metastability*) — 100, 1000 and 10,000 years by industry, with no source. A target per device also means more in a large product run than for a single unit.
- **Knee frequency** — pages use 0.32, 0.35 and 0.5 divided by the rise time. All are in use, but the notebook should say so once and link to it.
- **One-sixth rule** (*High-Speed Effects*) — it applies one sixth to the wavelength at the knee. Many texts apply it to the length of the edge, which is about three times stricter. The result matches the rule on *Signal Integrity Basics*, so it was left.

Added by the Embedded session:

- **Core power figures** (*CPU Cores & SoC Architecture*) — 100–200 mW for an A55 and 2–4 W for an A76. No source found.
- **NXP transceivers** (*CAN & LIN*) — the part numbers for partial networking come from search summaries. NXP's datasheets would not download.
- **BLE supervision timeout** (*Bluetooth*) — the factor of two comes from the specification as quoted in a search result. The specification itself would not load.
- **Extra cost of an MPU board, $5–15** (*Where MPUs Fit*) — no source, and memory prices move.
- **Master and slave wording** (*CAN & LIN*, *Bluetooth*, *I2S*) — current standards use other terms, such as commander and responder. A style choice, left alone.

Added by the Design session:

- **USB-C receptacle "extends about 3.3 mm from the board edge"** (*Connector Placement & Panel Design*) — looks like the shell height, not an overhang. No drawing opened.
- **Ceramic chip parts at 5–7 ppm/°C** (*Thermal Considerations*) — right for alumina resistors. Ceramic capacitors are probably nearer 10. No source found.
- **C0G "up to a few nanofarads"** (*Designing for Tolerance & Variation*) — 100 nF parts exist in larger packages. No source opened.
- **Oscillators failing in the cold** (*What Failed Quietly*) — "reduced transistor gain" may be the wrong reason for a CMOS oscillator.
- **Custom enclosure mold for $500** (*Constraints*) and other prices in the section — no source, and they move.
- **Breadboard contact current of about 1 A** (*Breadboarding Strategies*) — added in this session as a cautious general figure, without a datasheet.

Added by the Retro session:

- **Selenium, freeze spray, beryllium oxide, and hot-chassis hazards** — sourced from Wikipedia and one university page, not from a safety authority. The engineer should confirm the wording.
- **Old metallized-paper mains capacitors** (*Aging, Drift, and Failure Modes*) — well known in repair work, but no source could be opened.
- **Murata NME insulation class** (*Common Adapter Building Blocks*) — taken from a search summary. The datasheet would not download.
- **Carbon composition drift of 10–20%**, and the ages at which each capacitor type fails — typical figures, no source opened.
- **TY-250P transformer as 600:600** (*Worked Mini-Patterns*) — part number not checked.
- **RS-485 A/B naming "not standardized"** (*Legacy Signaling and Interfaces*) — the standard probably does define it and makers ignore it. The advice to swap the wires holds either way.

Added by the Architecture session:

- **Lead inductance of about 1 µH** (*"Works Alone" vs "Works Integrated"*, *Why Bench-Stable Designs Fail in Systems*) — added in this session as a rule-of-thumb figure for bench leads, without a source.
- **CMOS delay against temperature** (*Why Bench-Stable Designs Fail in Systems*) — the reversal in low-voltage processes is stated from general knowledge. No source opened.

## Gaps Filled

On 2026-12-29, at the owner's request. New pages: *Flux, Reluctance & the B-H Loop*, *Volt-Second Balance*, and *Resonant Energy Transfer*. New sections: coupled inductors on *Inductors*, and a worked magnetizing current on *Transformers*. Also 13 glossary terms and 5 formulas.

- [ ] The new pages were checked only by the model that wrote them, so they need an independent read
- [ ] An engineer must approve the warnings on *Volt-Second Balance* and *Resonant Energy Transfer*

## Starting a Session

> Read `notes/model-review.md` and `content/docs/vetting-plan.md`, then run the pilot.
