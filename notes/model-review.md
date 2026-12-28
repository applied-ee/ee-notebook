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

## Findings

| Date | Page | Claim | What is wrong | Evidence | Severity | Status |
|------|------|-------|---------------|----------|----------|--------|
| 2026-12-28 | *Class D Switching*, *Pulse-Based Encoding* | Dead-time distortion is worst at low levels | Mostly hidden below the ripple current, worst just above it | International Rectifier AN-1071, pages 9–10; calculation in the amplifier book | Misleading | Fixed |
| 2026-12-28 | *Class AB Output Stage* | 0.1–0.47 Ω emitter resistors drop 50–200 mV at full current | 0.5–2.4 V at 5 A | Ohm's law | Wrong | Fixed |
| 2026-12-28 | *Class AB Output Stage* and four others | Class AB removes crossover distortion | It reduces it | Calculation in the amplifier book | Wrong | Fixed |
| 2026-12-28 | *Refining Linear Amplifiers* | JFET inputs give lower distortion | Only against a plain bipolar pair | Calculation in the amplifier book; Douglas Self | Misleading | Fixed |
| 2026-12-28 | *Can I Probe Safely* | NCV confirms a breaker is off or a wire is dead before cutting | NCV can show voltage, never its absence | [Klein NCVT-7 instructions](https://data.kleintools.com/sites/all/product_assets/documents/instructions/klein/NCVT7_Instructions.pdf): voltage "could still be present"; [29 CFR 1910.333(b)(2)(iv)](https://www.law.cornell.edu/cfr/text/29/1910.333) requires testing the parts themselves | Unsafe | Logged |
| 2026-12-28 | *Can I Probe Safely* | 0 V DC with an AC reading indicates induced voltage | A live mains conductor reads exactly that | Reasoning; [29 CFR 1910.333(b)(2)(iv)](https://www.law.cornell.edu/cfr/text/29/1910.333) | Unsafe | Logged |
| 2026-12-28 | *Can I Probe Safely* | Check the meter on a live source before trusting it | Must be repeated after the test, or a meter that failed in between goes unnoticed | [Klein NCVT-7 instructions](https://data.kleintools.com/sites/all/product_assets/documents/instructions/klein/NCVT7_Instructions.pdf) (before and after); [29 CFR 1910.333(b)(2)(iv)](https://www.law.cornell.edu/cfr/text/29/1910.333) (over 600 V) | Misleading | Logged |
| 2026-12-28 | *Can I Probe Safely* | If voltage is present, discharge through a resistor | Never says to disconnect the supply first | Reasoning | Misleading | Logged |
| 2026-12-28 | *Can I Probe Safely* | A blown fuse makes a meter read 0 V | The fuse is normally in the current path, not the voltage path | *Is My Instrument Rated for This?*, Caveats | Misleading | Logged |
| 2026-12-28 | *Is My Instrument Rated* | CAT IV covers the primary side of a distribution transformer | That is medium voltage, thousands of volts. CAT IV is the low-voltage service | [Fluke multimeter guide](https://www.fluke.com/en-us/learn/blog/safety/multimeter-guide): CAT IV is "where low-voltage connection ... is made to utility power" | Unsafe | Logged |
| 2026-12-28 | *Is My Instrument Rated* | Swap glass fuses for HRC before mains work | A fuse swap does not upgrade a meter, and voltage inputs are often unfused | Same page, Caveats; reasoning | Unsafe | Logged |
| 2026-12-28 | *Isolation or Differential* | With the DUT isolated, clip the scope ground to circuit common | Omits that the clip earths the circuit again, so every other node becomes a shock hazard, and that an RCD/GFCI will not trip | [ESP on isolation transformers](https://sound-au.com/articles/iso-xfmr.htm) | Unsafe | Logged |
| 2026-12-28 | *Isolation or Differential* | Undersized isolation transformers saturate and stop isolating | Core flux follows volts per hertz, not load. Overload overheats; the windings stay separate | Transformer EMF equation | Wrong | Logged |
| 2026-12-28 | *Isolation or Differential* | Clipping ground to any node not at earth creates a short | Only if the circuit has another path to earth | Kirchhoff's current law | Misleading | Logged |
| 2026-12-28 | *Isolation or Differential* | DMMs in some modes are earthed through the power cord | A battery-powered DMM has no power cord | Reasoning | Imprecise | Logged |
| 2026-12-28 | *Isolation or Differential* | A differential reading that changes when reversed is a fault | It should change sign; only a change in magnitude is a fault | Definition of a differential input | Imprecise | Logged |
| 2026-12-28 | *Automotive* | Put the fuse at the connector or the vehicle fuse box | A fuse at the device end leaves the feed wire unprotected against a short to chassis | [ABYC E-11 excerpts, 11.10.1.1.1](https://stroboflash.com/searaydocs_public/Electrical%20-%20Battery%20-%20Charging/Blue%20Sea/2010_ABYCexcerpts.pdf): within 7 in of the source (marine rule, same physics) | Unsafe | Logged |
| 2026-12-28 | *Automotive* | Unidirectional TVS ahead of the reverse protection; reverse polarity is "blocked" | The TVS conducts forward and shorts the reversed battery through the fuse | [TI LM74700-Q1, 10.1.1.3](https://www.ti.com/document-viewer/lit/html/SNOSD17G/GUID-289C3604-723B-4C0E-83EF-113386470530) uses a bidirectional TVS that must survive reverse battery | Wrong | Logged |
| 2026-12-28 | *Automotive* | 5–10 J covers a real load dump | About 24–76 J for unsuppressed pulses clamped at 36 V | Calculation; pulse values from [MCC AN0005](https://solutions.mccsemi.com/hubfs/AN0005%20Load%20Dump%20Part%201%20PDF%20June%202026_v002.pdf) | Wrong | Logged |
| 2026-12-28 | *Automotive* | 18 V standoff TVS | Conducts during a 24 V jump start, which the page never mentions | [TI LM74700-Q1, 10.1.1.3](https://www.ti.com/document-viewer/lit/html/SNOSD17G/GUID-289C3604-723B-4C0E-83EF-113386470530): breakdown must exceed 24 V jump start and 35 V suppressed load dump | Misleading | Logged |
| 2026-12-28 | *Automotive* | Suppressed load dump is about 40 V per ISO 7637-2; faults reach 80 V | 35 V, and now in ISO 16750-2; the same page says over 100 V | [TI LM74700-Q1, 10.1.1.3](https://www.ti.com/document-viewer/lit/html/SNOSD17G/GUID-289C3604-723B-4C0E-83EF-113386470530); [MCC AN0005](https://solutions.mccsemi.com/hubfs/AN0005%20Load%20Dump%20Part%201%20PDF%20June%202026_v002.pdf) | Imprecise | Logged |
| 2026-12-28 | *ESD & Transients* | Unpowered ICs are more vulnerable because clamps have nowhere to send current | On-chip protection is designed for unpowered parts | [Sandia ESD tutorial](https://www.osti.gov/servlets/purl/1596218) | Misleading | Logged |
| 2026-12-28 | *ESD & Transients* | ESD lasts microseconds and carries microjoules | HBM time constant is 150 ns; energy is 0.2 mJ at 2 kV and 11 mJ at 15 kV | RC and ½CV² with the page's own HBM values | Imprecise | Logged |
| 2026-12-28 | *Isolation Transformer* | Ground clips can go on any point, and the DUT stays on a "floating reference" | Same omission as *Isolation or Differential*. The page also says never to earth the secondary, which the clip does | [ESP on isolation transformers](https://sound-au.com/articles/iso-xfmr.htm) | Unsafe | Logged |
| 2026-12-28 | *Isolation Transformer* | Plug in the DUT and it floats | Some units bond secondary neutral to earth, so it does not | [Tripp Lite IS1000](https://www.farnell.com/datasheets/2355263.pdf): "Neutral to ground bonding at the secondary" | Unsafe | Logged |
| 2026-12-28 | *Isolation Transformer* | Scope ground on a neutral-referenced node is a direct short across the line | Neutral is bonded to earth. It diverts load current through the scope; it is a line short only if hot and neutral are swapped | Same page, first paragraph of that section | Wrong | Logged |
| 2026-12-28 | *Isolation Transformer* | In a combined variac and isolation unit the variable output is not isolated | Everything after the isolating winding is isolated, in either order | *Variac*, Options 1 and 2 | Wrong | Logged |
| 2026-12-28 | *Isolation Transformer* | Undersized transformers saturate | As above | Transformer EMF equation | Wrong | Logged |
| 2026-12-28 | *Isolation Transformer* | Plugged-in equipment has its circuit ground at mains neutral | Only without an isolated supply | Reasoning | Imprecise | Logged |
| 2026-12-28 | *Variac* | Size by VA against the load | Current is the limit at every setting: a 10 A unit at 30 V gives 300 VA. No mention of an output fuse | [ESP on Variacs](https://sound-au.com/articles/variac.htm) | Misleading | Logged |
| 2026-12-28 | *Variac* | Ramp large motors up from 30% | Induction motors can stall and burn out; it suits brushed motors | [ESP on Variacs](https://sound-au.com/articles/variac.htm): "not recommended" | Misleading | Logged |
| 2026-12-28 | *Dim Bulb Tester* | 12 V version: fuse below the source's maximum | A car battery can supply hundreds of amps, so this allows a fuse far above the wire rating | Reasoning; [ABYC E-11 excerpts, 11.10.1.1.1](https://stroboflash.com/searaydocs_public/Electrical%20-%20Battery%20-%20Charging/Blue%20Sea/2010_ABYCexcerpts.pdf) | Unsafe | Logged |
| 2026-12-28 | *Dim Bulb Tester* | Brightness is roughly proportional to current | At half current the filament is near 1700 K and almost dark, so a dark bulb does not mean low current | Calculation: I²R = kT⁴ with R ∝ T^1.2 | Wrong | Logged |
| 2026-12-28 | *Power Source Selection* | Coin cells: "Safe" | A swallowed cell can kill a child; burns start within 2 hours | [CPSC, 88 FR 8692](https://www.govinfo.gov/content/pkg/FR-2023-02-09/html/2023-02356.htm) | Unsafe | Logged |
| 2026-12-28 | *Power Source Selection* | To parallel Li-ion cells, match internal resistance | Omits matching voltage first. A full and an empty 30 mΩ cell exchange about 20 A | Ohm's law: 1.2 V / 60 mΩ | Unsafe | Logged |
| 2026-12-28 | *Power Source Selection* | Coin cell energy density: Low | About 240 Wh/kg, above most Li-ion | [Panasonic CR2032](https://energy.panasonic.com/dam/master/pdf/en/datasheet/lithium/CR2032_Datasheet_EN.pdf): 225 mAh, 2.8 g | Wrong | Logged |
| 2026-12-28 | *Power Source Selection* | Solar yields 50–70% of rating averaged over a day | 5 kWh/m² per day is 21% over 24 h, before losses | Calculation | Wrong | Logged |
| 2026-12-28 | *Power Source Selection* | CC/CV to 4.2 V, with LFP listed as a lithium chemistry | LFP needs 3.5–3.65 V. A 4.2 V charger overcharges it | [TI SLUAAR1](https://www.ti.com/document-viewer/lit/html/SLUAAR1/GUID-4179A2DC-1E53-4720-82D2-A30D22B60009) | Misleading | Logged |
| 2026-12-28 | *Single-Transistor Class A* | Real resistive-load stages reach 20–25% | 25% needs the speaker as the collector load, with DC in it. Capacitor-coupled, the ceiling is 8.6% | Calculation | Misleading | Logged |
| 2026-12-28 | *Class B Push-Pull* | Dissipation scales with signal level | It peaks at about 40% of full power (4/π² of maximum output) | Calculation | Imprecise | Logged |
| 2026-12-28 | *Class B Push-Pull* | The dead zone is a discontinuity needing infinite loop gain | Stage gain is near zero there, so loop gain vanishes where it is needed | Reasoning | Imprecise | Logged |
| 2026-12-28 | *Class AB Output Stage* | Idle power is V_CC × I_Q | With split ±V_CC rails it is 2 × V_CC × I_Q | Calculation | Misleading | Logged |
| 2026-12-28 | *Class AB Output Stage* | Quiescent current is typically 10–50 mA | Optimum bias drops about 26 mV per emitter resistor: 55 mA at 0.47 Ω, 118 mA at 0.22 Ω, 260 mA at 0.1 Ω | Calculation; amplifier book | Misleading | Logged |
| 2026-12-28 | *Class AB Output Stage* | 78.5% and 50–65% both given for full power | The first is an ideal limit with no losses | Reasoning | Imprecise | Logged |
| 2026-12-28 | *The Complete Linear Architecture* | Loop gain reduces VAS clipping | A clipped stage has no gain left, so the loop is open | Definition of loop gain | Wrong | Logged |
| 2026-12-28 | *The Fork* | Switches drop V_CE(sat) | Class D uses MOSFETs, which drop I × R_DS(on) | *Class D Switching* | Imprecise | Logged |
| 2026-12-28 | *Class D Switching* | Audio near zero gives narrow pulses | Zero gives 50% duty; the negative peak gives narrow pulses | Same page, *Low idle power* | Wrong | Logged |
| 2026-12-28 | *Refining Linear Amplifiers* | MOSFETs are inherently resistant to thermal runaway | R_DS(on) is a switching property. In linear mode below the inflection point, current rises with temperature | [onsemi AND8199](https://www.onsemi.com/pub/Collateral/AND8199-D.PDF) | Wrong | Logged |
| 2026-12-28 | *Energy Over Time* | 11.1 Wh is nearly four times 3.6 Wh | 3.1 times | Calculation | Wrong | Logged |
| 2026-12-28 | *Energy Over Time* | An inductor running hot after switch-off means poor flyback suppression | The stored energy goes into the switch, as a voltage spike | ½LI²: 5 µJ in the page's example | Misleading | Logged |
| 2026-12-28 | *Diodes* | High forward voltage under load suggests overheating | Heat lowers V_f. High V_f suggests too much current | Same page, −2 mV/°C | Imprecise | Logged |
| 2026-12-28 | *Linear Regulators* | In dropout, reduce the input-output differential | That makes it worse | Definition of dropout | Wrong | Logged |
| 2026-12-28 | *Linear Regulators* | Too much ESR only slows transient response | It can also cause oscillation | [TI SLVA115A](https://www.ti.com/lit/an/slva115a/slva115a.pdf): 0.1–20 Ω window | Misleading | Logged |
| 2026-12-28 | *Frequency Response* | A 100 MHz scope reads a 50 MHz signal 3 dB low | 1.0 dB low; it is 3 dB at 100 MHz | Calculation | Wrong | Logged |
| 2026-12-28 | *Frequency Response* | Cable capacitance and a 10 kΩ load set a 50 kHz cutoff | The source impedance sets it | Calculation: parallel R | Wrong | Logged |
| 2026-12-28 | *Frequency Response* | A capacitor's series resonance amplifies noise | Series resonance is the impedance minimum. Parallel resonance between capacitors is the problem | *Decoupling at RF* | Wrong | Logged |
| 2026-12-28 | *Frequency Response* | Step overshoot indicates gain peaking | Q between 0.5 and 0.707 overshoots with no peaking (Butterworth: 4.3%) | Calculation | Imprecise | Logged |
| 2026-12-28 | *Logic Families* | CMOS noise margin at 5 V is 2.5 V | About 1.25 V guaranteed at 4.5 V; V_IL is 1.35 V, not mid-supply | [TI SN74HC04](https://www.ti.com/lit/ds/symlink/sn74hc04.pdf) | Wrong | Logged |
| 2026-12-28 | *Logic Families* | 74HCT245 drives 24 mA | 6 mA | [TI SN74HCT245](https://www.ti.com/lit/ds/symlink/sn74hct245.pdf) | Wrong | Logged |
| 2026-12-28 | *Logic Families* | SPI needs bidirectional level shifting | Each SPI line has one direction | Definition of MOSI/MISO | Wrong | Logged |
| 2026-12-28 | *Logic Families* | The hazard is the 3.3 V chip powering up first | It is the 5 V chip powering up first | The sentence contradicts itself | Wrong | Logged |
| 2026-12-28 | *Logic Families* | 74HC replaces 74LS in most applications | Not when driven by TTL: 2.4 V output against a V_IH of 3.15 V. That is what HCT is for | [TI SN74HC04](https://www.ti.com/lit/ds/symlink/sn74hc04.pdf) | Misleading | Logged |
| 2026-12-28 | *Signal Integrity Basics* | AC termination RC must far exceed the bit period | Works for DC-balanced signals such as clocks, not random data | [Howard Johnson](https://sigcon.com/Pubs/news/2_24.htm) | Misleading | Logged |
| 2026-12-28 | *Signal Integrity Basics* | Thevenin termination draws less DC | Halves peak driver current but draws divider current all the time: 16.5 mA at 3.3 V | Calculation | Misleading | Logged |
| 2026-12-28 | *Signal Integrity Basics* | 1 ns > 2 × 0.5 ns | They are equal | Arithmetic | Imprecise | Logged |
| 2026-12-28 | *SPI & I2C* | Wrong SPI mode can swap MSB and LSB | Mode shifts data; bit order is a separate setting | Definition of CPOL/CPHA | Wrong | Logged |
| 2026-12-28 | *SPI & I2C* | Any number of I2C devices if addresses differ | Bus capacitance limits it: 4.7 kΩ at 100 kHz allows about 250 pF | [TI SLVA689](https://www.ti.com/lit/an/slva689/slva689.pdf); calculation | Misleading | Logged |
| 2026-12-28 | *Determinism & Timing* | RapiTime is a static analysis tool | It is a hybrid of measurement and static analysis | [Rapita](https://www.rapitasystems.com/products/rapitime) | Wrong | Logged |
| 2026-12-28 | *Determinism & Timing* | ±1 µs of audio jitter is significant | It is ruinous at the converter: 44 dB SNR at 1 kHz. Buffered I2S hides ISR jitter from the DAC | Calculation | Misleading | Logged |
| 2026-12-28 | *Determinism & Timing* | Worst jitter is the sum of higher-priority ISRs | Each can fire more than once, and masked interrupts add blocking time | Reasoning | Imprecise | Logged |
| 2026-12-28 | *Free-Space Path Loss* | −75 dBm at 10 m is 15 dB below FSPL | 40 dB below, with the page's own link budget | Calculation: +20 +3 −60 +2 = −35 dBm | Wrong | Logged |
| 2026-12-28 | *Free-Space Path Loss* | 3 m of RG-174 loses 3 dB at 2.4 GHz | About 5 dB | [Fairview RG174](https://www.fairviewmicrowave.com/content/dam/infinite-electronics/product-assets/fairview-microwave/product-datasheets/RG174.pdf), 32 dB/100 ft at 1 GHz, scaled by √f | Imprecise | Logged |
| 2026-12-28 | *RF Capacitors & Inductors* | Capacitor SRF table | 2 to 10 times too high for most entries. 100 nF at 100–250 MHz needs 4–25 pH of ESL | [AVX, Parasitic Inductance of MLCCs](https://kyocera-avx.com/docs/techinfo/CeramicCapacitors/parasitc.pdf): 870 pH (0603), 1050 pH (0805); calculation | Wrong | Logged |
| 2026-12-28 | *RF Capacitors & Inductors* | Q of 100 loses 1% per cycle | 6.3%. The definition is missing a factor of 2π | Definition of Q | Wrong | Logged |

### Outside the Pilot Pages

Found while searching for repeats or settling a lead. Not counted in the pilot rate.

| Page | Problem | Severity | Status |
|------|---------|----------|--------|
| *Bench Tooling*, glossary | Isolation transformer: same omission, that a scope clip earths the circuit again | Unsafe | Logged |
| *Decoupling at RF* | Same capacitor SRF error, in a table and four sentences. The page's own ESL figure (0.3–1.0 nH) contradicts it | Wrong | Logged |
| *RF Connectors and Transitions* | RG-174 loss at 2.4 GHz given as 1.1 dB/m, which is the 1 GHz figure; about 1.6 dB/m | Wrong | Logged |
| *Operating Regions* (lead) | Says both transistors are slightly off in Class AB. That is Class B | Wrong | Logged |
| *Measurement and Perception* (lead) | A filter does not hide the harmonics at 1 kHz: twenty fit below 20 kHz. Loop gain is higher at 1 kHz, so there is less distortion to see | Wrong | Logged |
| *Cables as Components*, *Coax, Twisted Pair, Microstrip, Stripline* | Coax loss tables: RG-174 at 1 GHz is 33 dB per 100 m, but the datasheet gives 32 dB per 100 **feet**. The other rows look mislabeled the same way, about 3.3 times too low | Wrong | Open: check every row in the Radio & RF session |

### Open

Left as they are, because no source could be opened or the choice is the owner's.

- **RF exposure and RF burns** — a second search found no page. It is a real gap; someone has to decide what to write.
- **Wrist straps and high voltage** (*ESD & Transients*) — the page never says not to wear one near exposed high voltage. Search results cite a 250 V limit from ESD TR20.20, but the pages would not open. **Safety question for the engineer review.**
- **CRT anode listed under "100V–800V+"** (*Voltage & Energy Domain*) — believed to be tens of kilovolts, beyond any ordinary meter. No source opened. **Safety question for the engineer review.**
- **CAT I and scope probes** (*Is My Instrument Rated*) — whether CAT I still exists in current IEC 61010, and whether common 10× probes are CAT I or CAT II.
- **"Never charge unattended without a protection circuit"** (*Power Source Selection*) — implies that unattended charging is fine with one.
- **Slow ramp on switching supplies** (*Variac*) — they draw more current at low voltage. Is a slow bring-up harmful?
- **"Self-oscillating ... sigma-delta"** (*Class D Switching*, *Lessons and Canonical Structure*) — sigma-delta modulators are normally clocked. The Analog Devices article would not load.
- **MAX17710 as a power-path IC** (*Power Source Selection*), **piezo injector voltage** (*Automotive*), **supercapacitor ESR against batteries** (*Energy Over Time*), **74AC edge rates** (*Logic Families*), **inductor Q at 100 and 900 MHz, and ferrite multilayer SRF** (*RF Capacitors & Inductors*), **regulated amplifier supplies** (*The Complete Linear Architecture*).

## Starting a Session

> Read `notes/model-review.md` and `content/docs/vetting-plan.md`, then run the pilot.
