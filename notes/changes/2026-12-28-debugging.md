# Before and After: Debugging, Failure & Repair

96 changes on 20 pages, taken from git (`e3189be` to `a277674`). Pages with an unsafe finding come first. Only the sentences that changed are shown; […] marks text left out. Tick a page once you have checked it.

**Why** lists the findings logged for the page in [model-review.md](../model-review.md), all sessions included.

## Bench Tooling

- [ ] Checked · [`content/docs/debugging/bench-tooling.md`](../../content/docs/debugging/bench-tooling.md)

**Why**

- **Unsafe:** "Remove conformal coating by burning through it with an iron" → Hot work on polyurethane gives off isocyanates, which cause asthma. The page only says "produces fumes" *([HSE MR6](https://www.hse.gov.uk/pubns/guidance/mr6.pdf), written for painted metal; the chemistry is the same)*
- **Unsafe:** "A wrist strap "must be connected to ground"" → Omits the 1 MΩ resistor in the cord, and that a strap must not be worn around exposed circuits of 250 V or more. A strap wired straight to ground makes a shock worse *([ESD Association, Part 3](https://www.esda.org/esd-overview/esd-fundamentals/part-3-basic-esd-control-procedures-and-materials/))*
- **Unsafe:** "Clean with IPA, aerosol flux remover and contact cleaner" → Never says that they are flammable. IPA flashes at 12 °C, below room temperature, and it is used next to a hot iron *([PubChem, flash point](https://pubchem.ncbi.nlm.nih.gov/compound/3776))*
- **Unsafe:** Isolation transformer: same omission, that a scope clip earths the circuit again
- **Wrong:** "Power semiconductors are robust against ESD" → Power MOSFETs are rated 100–2,000 V, the same range as CMOS. The next sentence of the page says so too *([onsemi AND9059](https://onsemi.com/pub/Collateral/AND9059-D.PDF))*
- **Misleading:** "Rosin fume is irritating; a carbon-filter fan is enough" → Rosin fume is a top cause of occupational asthma. Bench boxes are of limited use without a HEPA filter *([HSE](https://www.hse.gov.uk/asthma/solderers.htm))*
- **Misleading:** "Pink poly bags protect parts in storage and transit" → They only avoid making charge. Outside a protected area the package must also shield against discharge *([ESD Association, Part 3](https://www.esda.org/esd-overview/esd-fundamentals/part-3-basic-esd-control-procedures-and-materials/))*
- **Misleading:** "Do not mix: lead-free joints reworked with leaded solder are unreliable" → Depends on how much lead ends up in the joint. 2–5% can shorten fatigue life, but the mix is probably no worse than tin-lead *([SMT007](https://iconnect007.com/article/48909/reworking-leadfree-solder-in-pcb-assembly/48912/smt))*
- **Misleading:** "Ceramic tweezers are for working near live circuits" → They are not rated insulated tools. Fine for low voltage only *(Reasoning)*
- **Imprecise:** "Temperature-controlled stations hold their setpoint whatever the load" → Only within their power. The next row says a 25 W iron cannot *(Reasoning)*

### 1. Soldering Station

**Before**

> \| Temperature control \| Consistent tip temperature under load. Uncontrolled irons cool down when touching a large pad and can't recover quickly. Temperature-controlled stations maintain setpoint regardless of thermal demand. \|

**After**

> \| Temperature control \| Consistent tip temperature under load. Uncontrolled irons cool down when touching a large pad and can't recover quickly. Temperature-controlled stations hold their setpoint far better, within the limits of their wattage. \|

### 2. Reflow Basics

**Before**

> Don't mix — lead-free joints reworked with leaded solder have unreliable metallurgy.

**After**

> Avoid mixing where reliability matters: a small amount of lead (around 2–5%) in a lead-free joint can shorten its fatigue life. For bench repairs, leaded solder on a lead-free joint is common and probably no worse than an ordinary leaded joint. Wick off the old solder first. BGAs are the exception, because the balls and the paste may not mix fully.

### 3. Tweezers

**Before**

> \| **Ceramic tip** \| Non-conductive, heat-resistant \| Working near live circuits, holding during hot air \|

**After**

> \| **Ceramic tip** \| Non-conductive, heat-resistant \| Holding during hot air, adjusting parts in low-voltage circuits. Not a rated insulated tool, so never for mains \|

### 4. IPA and Brushes

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **IPA is highly flammable.** Its vapor can ignite at 12°C and above, so at room temperature it is always ready to burn. Many aerosol flux removers and contact cleaners are flammable too. Power the equipment off, keep the iron and hot air away, ventilate, and let everything dry before switching anything on.

### 5. Conformal Coating Removal

**Before**

> \| **Thermal** \| Soldering iron burns through coating \| Works for spot rework. Produces fumes — use fume extraction. \|

**After**

> \| **Thermal** \| Soldering iron burns through coating \| Last resort. Heating polyurethane coatings gives off isocyanates, which can cause permanent asthma. Identify the coating first; if it is urethane or unknown, use solvent or scrape it instead. A small carbon-filter fan is not enough protection \|

### 6. ESD Handling

**Before**

> \| **Wrist strap** \| Keeps you at the same potential as the mat and circuit \| Must be connected to ground. Check with a wrist strap tester. \|

**After**

> \| **Wrist strap** \| Keeps you at the same potential as the mat and circuit \| Must be connected to ground through the cord's built-in resistor, usually 1 MΩ. Check with a wrist strap tester. \|

### 7. ESD Handling

**Before**

> \| **ESD-safe packaging** \| Protects components in storage and transit \| Pink poly bags dissipate charge; black conductive bags for higher sensitivity. \|

**After**

> \| **ESD-safe packaging** \| Protects components in storage and transit \| Pink poly bags only avoid generating charge, so they suit storage at a protected bench. For transit, use metallized shielding bags, which also block a discharge from outside. \|
>
> **Warning**
>
> **Never wire a wrist strap straight to ground, and never wear one around exposed circuits of 250V or more.** The resistor in the cord limits the current if a hand touches something live. It is typically rated for only 250V. Without it, the strap makes any shock worse.

### 8. ESD Handling

**Before**

> Through-hole resistors and power semiconductors are robust. CMOS logic, microcontrollers, and MOSFETs are sensitive.

**After**

> Through-hole resistors and power bipolar transistors are robust. CMOS logic, microcontrollers, and MOSFETs are sensitive, including big power MOSFETs, whose gates can fail at 100–2,000V.

### 9. Fume Extraction

**Before**

> The fumes are irritating and potentially harmful with prolonged exposure.

**After**

> The fumes do more than irritate: fume from rosin (colophony) flux is one of the top causes of occupational asthma, and once someone is sensitized, tiny amounts can set it off. Lead gets into the body mostly by swallowing it, so wash hands after soldering and before eating.

### 10. Fume Extraction

**Before**

> \| **Bench-top extractor** \| Fan draws fumes through activated carbon filter \| Personal protection, occasional soldering \|

**After**

> \| **Bench-top extractor** \| Fan draws fumes through activated carbon filter \| Occasional soldering. Carbon alone doesn't stop the smoke particles, so choose one with a HEPA filter \|

## Diagnosing Magnetics on the Bench

- [ ] Checked · [`content/docs/debugging/diagnosing-magnetics.md`](../../content/docs/debugging/diagnosing-magnetics.md)

**Why**

- **Unsafe:** "Measure a sense resistor with a scope referenced to one side" → The clip earths that node. On an inductor it can short the output or switch node, and on a mains converter it is explosive *(*Oscilloscope*)*
- **Unsafe:** "Touch test: too hot to touch above 60 °C" → In a mains supply the core and heatsink can be live *(Reasoning)*
- **Wrong:** "In a half or full bridge, shoot-through short-circuits the transformer" → The current goes straight through the two switches and bypasses the transformer. Only push-pull shorts the winding *(Reasoning)*
- **Wrong:** "A sense resistor shows current "with full bandwidth"" → Inductance takes over: 10 mΩ with 1 nH above 1.6 MHz *(Calculation)*
- **Misleading:** "Hotter at higher frequency, same voltage: the core material is wrong" → At a fixed voltage flux falls as frequency rises, so core loss usually falls too. Suspect the winding's AC resistance first *(Calculation from the slopes in [TDK N87](https://www.tdk-electronics.tdk.com/download/528882/71e02c7b9384de1331b3f625ce4b2123/pdf-n87.pdf))*
- **Misleading:** "Core losses rise with temperature, so they run away" → Power ferrite loss falls until about 100 °C and rises only beyond. Copper loss rises throughout *([TDK N87](https://www.tdk-electronics.tdk.com/download/528882/71e02c7b9384de1331b3f625ce4b2123/pdf-n87.pdf))*
- **Misleading:** "One side of the core hotter means DC bias in a push-pull" → The same flux passes through the whole path. DC bias heats one switch more, not one side of the core *(Reasoning)*
- **Misleading:** "With a saturated inductor, the IC's current limit has not been reached" → Saturation causes current spikes, which usually trip the peak limit early. That is why it drops out *(Reasoning)*
- **Imprecise:** "Ringing that will not damp means too little snubber resistance" → The resistor has to match the ringing impedance, and the capacitor has to be big enough. More is not better *(Reasoning)*

### 1. Ringing from Leakage Inductance

**Before**

> - **Problematic:** Large ring amplitude approaching the switch's voltage rating, or a ring that doesn't damp (indicating insufficient snubber resistance)

**After**

> - **Problematic:** Large ring amplitude approaching the switch's voltage rating, or a ring that doesn't damp (a missing or badly matched snubber: the resistor should be close to the ringing circuit's own impedance, and the capacitor several times the parasitic capacitance)

### 2. Cross-Conduction / Shoot-Through

**Before**

> In a half-bridge or full-bridge converter, if both switches conduct simultaneously (dead-time too short, gate driver malfunction), the transformer sees a short circuit. Current spikes to the supply rail limit, and the transformer current waveform shows sharp, high-amplitude spikes at the switching transitions.

**After**

> In a half-bridge or full-bridge converter, if both switches conduct simultaneously (dead-time too short, gate driver malfunction), the supply is shorted straight through the two switches. The current bypasses the transformer, so look for sharp spikes in the switch or input current, not in the transformer current. A push-pull converter is different: both switches on at once does short the transformer's primary, and the spikes show up there.

### 3. Sense Resistor

**Before**

> - Measured with a differential probe or an oscilloscope referenced to one side of the resistor

**After**

> - Measured with a differential probe. An ordinary scope probe works only if one side of the resistor is already at ground

### 4. Sense Resistor

**Before**

> - Shows both DC and AC with full bandwidth

**After**

> - Shows both DC and AC, up to the point where its own inductance takes over: about 1.6 MHz for 10 milliohms with 1 nH. Above that, fast edges show false spikes

### 5. Sense Resistor

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **A scope's ground clip is connected to earth.** Clipping it to one side of a sense resistor in series with an inductor can short the output or the switch node, and on the primary side of a mains supply the result can be explosive. See [Isolation or Differential]({{< relref "/docs/measurement/safety-high-energy/isolation-differential" >}}).

### 6. What Temperature Indicates

**Before**

> \| Core gets hotter as frequency increases (same voltage) \| Core loss is frequency-dependent and this core material isn't suited for the operating frequency \|

**After**

> \| Core gets hotter as frequency increases (same voltage) \| Suspect the winding first: skin and proximity effects raise its AC resistance. At a fixed voltage the flux swing falls as frequency rises, so core loss usually falls. If the core is still the hotter part, the material isn't suited to that frequency \|

### 7. What Temperature Indicates

**Before**

> \| Temperature increases over time without reaching equilibrium \| Thermal runaway — losses are increasing with temperature faster than heat can escape. Ferrite saturation decreasing with temperature is the usual suspect \|

**After**

> \| Temperature increases over time without reaching equilibrium \| Thermal runaway — losses are increasing with temperature faster than heat can escape. Usual suspects: saturation flux falling as the ferrite heats, and copper resistance rising. Core loss joins in only above its minimum, around 100°C for a common power ferrite (N87); below that it falls as the core warms \|

### 8. What Temperature Indicates

**Before**

> \| One side of the core is hotter than the other \| Asymmetric flux (DC bias in a push-pull converter), or a winding defect causing localized heating \|

**After**

> \| One side of the core is hotter than the other \| A winding defect, a crack or uneven gap, uneven airflow, or a hot neighbor. The same flux passes through the whole core, so DC bias in a push-pull shows up as one hot switch instead \|

### 9. Quick Functional Checks Without Instruments

**Before**

> - **Touch test:** If the component is too hot to touch (above ~60°C), something may be wrong — or the design runs hot by intention.

**After**

> - **Touch test (low-voltage circuits only):** In a mains supply, the core and heatsinks can be live, so use an IR thermometer or thermal camera. On a low-voltage board, if the component is too hot to touch (above ~60°C), something may be wrong — or the design runs hot by intention.

### 10. In Practice

**Before**

> The IC's current limit hasn't been reached; the inductor's physics has been exceeded.

**After**

> The average current is still below the rating, but saturation makes the current spike at the end of each cycle, and that spike trips the IC's peak current limit early.

## Common Failure Modes & Patterns

- [ ] Checked · [`content/docs/debugging/failure-modes-and-patterns.md`](../../content/docs/debugging/failure-modes-and-patterns.md)

**Why**

- **Unsafe:** "Feel for hot components; touch test" → No condition. In mains equipment, heatsinks and cores can be live. Also on *Diagnosing Magnetics* *(Reasoning)*
- **Wrong:** "Electrolytic ESR is worse when hot" → The reverse. ESR falls as it warms, so a worn capacitor fails on a cold start and recovers *([Nichicon technical notes](https://www.nichicon.co.jp/english/products/pdf/aluminum.pdf), Fig. 1-11)*

### 1. Thermal Failures

**Before**

> - Electrolytic capacitors with rising ESR — worse when hot

**After**

> - Electrolytic capacitors with rising ESR — worse when cold. ESR falls as the electrolyte warms, so a worn capacitor often fails on a cold start and then recovers. Heat does the long-term damage, by drying it out

### 2. Thermal Failures

**Before**

> **Caution:** Heat guns can damage components.

**After**

> **Caution:** This means working on a running circuit, so use it only on low-voltage equipment, or stay clear of the mains side. Heat guns can damage components.

### 3. Pattern Recognition Table

**Before**

> \| Works then dies after seconds \| Thermal shutdown, overcurrent, short \| Feel for hot components, measure current \|

**After**

> \| Works then dies after seconds \| Thermal shutdown, overcurrent, short \| Look for hot components, by thermal camera or IR thermometer; measure current \|

### 4. Pattern Recognition Table

**Before**

> \| Consumes too much current \| Shorted component, latch-up, oscillation \| Current draw, thermal imaging / touch test \|

**After**

> \| Consumes too much current \| Shorted component, latch-up, oscillation \| Current draw, thermal imaging \|
>
> **Warning**
>
> **Don't check for heat by touch in mains equipment.** Heatsinks, transistor tabs, and transformer cores can be live. Touch is only for low-voltage circuits, and even there a shorted part can burn a finger. See [Can I Probe This Safely?]({{< relref "/docs/measurement/safety-high-energy/can-i-probe-safely" >}}).

## Rework & Repair Techniques

- [ ] Checked · [`content/docs/debugging/rework-and-repair.md`](../../content/docs/debugging/rework-and-repair.md)

**Why**

- **Unsafe:** "Starts desoldering without removing power" → Omits disconnecting mains and batteries, and discharging capacitors *(Reasoning)*
- **Wrong:** "Glue a lifted pad with super glue, then solder it" → Loctite 401 keeps about a third of its strength at 140 °C, and soldering is far hotter. The accepted repair uses epoxy or a dry film adhesive. Said twice *([Loctite 401](https://datasheets.tdx.henkel.com/LOCTITE-401-en_GL.pdf); [IPC-7721 methods](https://iconnect007.com/article/110151/pcb-pad-repair-techniques/110154/smt))*

### 1. Rework & Repair Techniques

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **Remove all power before soldering.** Unplug the mains, disconnect batteries, and discharge the capacitors, then measure to confirm. A grounded iron touching a live board can short it to earth, and a charged mains capacitor can kill. See [Can I Probe This Safely?]({{< relref "/docs/measurement/safety-high-energy/can-i-probe-safely" >}}).

### 2. Pad Care

**Before**

> - **If a pad lifts**, it can sometimes be glued back with cyanoacrylate (super glue) and re-soldered carefully.

**After**

> - **If a pad lifts**, it can sometimes be glued back with heat-resistant two-part epoxy and re-soldered carefully once cured. Super glue (cyanoacrylate) is a poor choice: one common grade keeps only about a third of its strength at 140°C, and soldering is far hotter, which also drives off irritating fumes.

### 3. Pad Repair

**Before**

> Glue the pad back to the board with cyanoacrylate

**After**

> Glue the pad back to the board with heat-resistant two-part epoxy, hold it flat, and let it cure fully

## Tools & Fixtures for Debugging

- [ ] Checked · [`content/docs/debugging/tools-and-fixtures/_index.md`](../../content/docs/debugging/tools-and-fixtures/_index.md)

**Why**

- **Unsafe:** "A ¼ W or ½ W series resistor is fine for first power-up" → Into a short, 47 Ω at 5 V burns 0.53 W, 47 Ω at 12 V 3 W, and 10 Ω at 12 V 14 W *(Calculation)*
- **Misleading:** "A dim bulb absorbs the fault current instead of the circuit" → It limits current but gives no protection from shock. Already on *Dim Bulb Tester* *(*Dim Bulb Tester*)*
- **Imprecise:** "Lists one fixture page" → There are twelve *(The folder)*

### 1. Series Resistor Tricks

**Before**

> - **Buys time to react** — instead of instant damage, the result is a warm resistor and a sagging rail. Plenty of time to notice and power down

**After**

> - **Buys time to react** — instead of instant damage, the result is a hot resistor and a sagging rail. There is time to notice and power down, if the resistor is rated for it

### 2. Series Resistor Tricks

**Before**

> A ¼ W or ½ W resistor is usually fine for initial bring-up. If the circuit needs more current, use a beefier resistor or reduce the resistance — but at that point the "is it shorted?" phase is probably over.

**After**

> **Size the resistor for a dead short:** P = V²/R. A small resistor can glow, smoke, or start a fire:

### 3. Series Resistor Tricks

**Before**

> **Dim bulb tester — the same idea at higher power:** For mains-powered equipment (home amplifiers, power supplies, tube gear), wire an incandescent light bulb in series with the AC input. If the circuit is healthy, the bulb glows dimly or not at all — the load draws normally and most of the voltage drops across the circuit. If there's a short, the bulb lights up fully and absorbs the fault current instead of the circuit. A 60–100 W bulb is typical for mains work. For 12 V car amplifiers, a 12 V automotive tail light or headlamp bulb does the same job. Same principle as the series resistor — a filament bulb is just a power resistor that provides a visible indicator for free.

**After**

> \| Supply \| Resistor \| Power into a short \|
>
> \|--------\|----------\|--------------------\|
>
> \| 3.3 V \| 47 Ω \| 0.23 W \|
>
> \| 5 V \| 47 Ω \| 0.53 W \|
>
> \| 12 V \| 47 Ω \| 3.1 W \|
>
> \| 5 V \| 10 Ω \| 2.5 W \|
>
> \| 12 V \| 10 Ω \| 14 W \|
>
> Pick a rating of at least twice the figure, and keep it off the bench surface. If the circuit needs more current, use a beefier resistor or reduce the resistance — but at that point the "is it shorted?" phase is probably over.
>
> **Dim bulb tester — the same idea at higher power:** For mains-powered equipment (home amplifiers, power supplies, tube gear), wire an incandescent light bulb in series with the AC input. If the circuit is healthy, the bulb glows dimly or not at all — the load draws normally and most of the voltage drops across the circuit. If there's a short, the bulb lights up fully and absorbs the fault current instead of the circuit. A 60–100 W bulb is typical for mains work. For 12 V car amplifiers, a 12 V automotive tail light or headlamp bulb does the same job. Same principle as the series resistor, except that a filament's resistance rises 10 to 15 times as it heats, so it hardly hinders a small load and holds back a large one. It limits fault current but gives no protection from shock: everything on the mains side is still live. See [Dim Bulb Tester]({{< relref "dim-bulb-tester" >}}).

### 4. DUT-Specific Fixtures

**Before**

> *(nothing)*

**After**

> - **[Adjustable Load Bank]({{< relref "adjustable-load-bank" >}})** — Loading power supplies and batteries

### 5. DUT-Specific Fixtures

**Before**

> *(nothing)*

**After**

> - **[Breakout and Adapter Cables]({{< relref "breakout-adapter-cables" >}})** — Connecting instruments to circuits
>
> - **[Capacitor Substitution Box]({{< relref "capacitor-substitution-box" >}})** — Trying capacitor values
>
> - **[Current Shunt Fixture]({{< relref "current-shunt-fixture" >}})** — Measuring current as a voltage
>
> - **[Decade Resistance Box]({{< relref "decade-resistance-box" >}})** — Trying resistor values
>
> - **[Dim Bulb Tester]({{< relref "dim-bulb-tester" >}})** — Limiting fault current in mains equipment
>
> - **[Isolation Transformer]({{< relref "isolation-transformer" >}})** — Separating equipment from mains earth
>
> - **[Loopback Plugs]({{< relref "loopback-plugs" >}})** — Testing an interface against itself
>
> - **[Signal Injector]({{< relref "signal-injector" >}})** — Feeding a test tone into a stage
>
> - **[Signal Tracer]({{< relref "signal-tracer" >}})** — Listening to a stage
>
> - **[Variac]({{< relref "variac" >}})** — Adjusting mains voltage

## Adjustable Load Bank

- [ ] Checked · [`content/docs/debugging/tools-and-fixtures/adjustable-load-bank.md`](../../content/docs/debugging/tools-and-fixtures/adjustable-load-bank.md)

**Why**

- **Unsafe:** "Discharge a battery into a home-made MOSFET load" → No fuse, no low-voltage cutoff, no polarity check. A failed MOSFET usually shorts, and then so is the battery *(Reasoning)*
- **Wrong:** "1, 1.5 and 3 A resistors give a 0.5 A step, with some non-linearity" → No combination gives 0.5 A, and at a fixed voltage the currents add exactly *(Calculation)*
- **Wrong:** "Resistor loads cannot do fast transients" → A resistor switched by a MOSFET is one of the fastest load steps there is. Hand switches bounce *(Reasoning)*
- **Misleading:** "Use an IRFZ44 or IRFP150 as a linear load" → Switching MOSFETs can form hot spots and fail in linear mode well inside their power rating *([Nexperia MOSFET handbook](https://mouser.com/pdfdocs/Nexperia_MOSFET_Handbook.pdf), thermal runaway in linear mode)*

### 1. DIY Electronic Load

**Before**

> *(nothing)*

**After**

> **Choose the MOSFET by its safe operating area, not its wattage.** Ordinary switching MOSFETs like those above can form hot spots in this linear mode and fail well inside their power rating. Look for a DC curve in the datasheet's safe operating area graph, stay far below it, and share the power between several devices with a sense resistor each. A failed MOSFET usually shorts, so put a fuse in series with the source.

### 2. Battery Capacity Test

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **Fuse the battery at its terminal, and use a load that cuts off by itself.** A failed load can short the battery, and an over-discharged lithium cell can catch fire when it is next charged. Check polarity before connecting, set the low-voltage cutoff first, work on a non-flammable surface, and don't leave the test unattended. A simple home-made load has none of these protections.

### 3. Building a Simple Resistive Load

**Before**

> Switch combinations in parallel give you 0.5A, 1A, 1.5A, 2.5A, 3A, 4A, 4.5A, and 5.5A steps (with some non-linearity due to parallel resistance).

**After**

> Switch combinations in parallel give you 1A, 1.5A, 2.5A, 3A, 4A, 4.5A, and 5.5A steps. At a fixed voltage the currents simply add.

### 4. Limitations

**Before**

> **Dynamic response:** Resistor-based loads can't do fast transients. Electronic loads vary in their transient capability.

**After**

> **Dynamic response:** Electronic loads vary in their transient capability, and their control loop and leads limit how fast they step. A resistor switched by a MOSFET close to the supply gives some of the fastest steps available. Switching by hand is no use for this, because the contacts bounce.

## Breakout and Adapter Cables

- [ ] Checked · [`content/docs/debugging/tools-and-fixtures/breakout-adapter-cables.md`](../../content/docs/debugging/tools-and-fixtures/breakout-adapter-cables.md)

**Why**

- **Unsafe:** "Use BNC-to-clip and BNC-to-banana leads on any circuit" → The black lead is the scope's earth. On a mains-connected circuit it is a short *(*Oscilloscope*)*
- **Misleading:** "Bare clips, grabbers and banana plugs, with no voltage limit" → Exposed metal is for low voltage. Mains work needs shrouded leads with a CAT rating *(*Is My Instrument Rated*)*
- **Misleading:** "Extend the scope ground lead to reach further" → Adds ringing. The same section goes on to say so *(*Ground Connection*)*

### 1. BNC Adapters

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **On a scope, the black lead of any BNC adapter is connected to earth.** Clipping it to a point that isn't at earth potential shorts that point, and on a mains-connected circuit the result can be explosive. These adapters also skip the 10x probe, so the full voltage reaches the scope's input. See [Isolation or Differential]({{< relref "/docs/measurement/safety-high-energy/isolation-differential" >}}).

### 2. Probe Ground Management

**Before**

> - **Ground lead extensions:** Add a short wire with an alligator clip to reach further

**After**

> - **Ground lead extensions:** Add a short wire with an alligator clip to reach further, for DC and audio only. Every added centimeter means more ringing on fast edges

### 3. Quality and Reliability

**Before**

> - **Appropriate ratings:** Voltage and current ratings that match your use case

**After**

> - **Appropriate ratings:** Voltage and current ratings that match your use case. Bare alligator clips, grabbers, and unshrouded banana plugs expose metal, so keep them to low voltage. For mains, use shrouded leads with a CAT rating ([Is My Instrument Rated?]({{< relref "/docs/measurement/safety-high-energy/instrument-ratings" >}}))

## Current Shunt Fixture

- [ ] Checked · [`content/docs/debugging/tools-and-fixtures/current-shunt-fixture.md`](../../content/docs/debugging/tools-and-fixtures/current-shunt-fixture.md)

**Why**

- **Unsafe:** "Avoid the ground problem by measuring on the high side" → With an earthed scope this shorts the supply rail to earth. Only a differential probe or isolated input helps *(*Oscilloscope*)*
- **Wrong:** "A shunt has no bandwidth limit" → Its inductance is the limit: 5 nH exceeds 100 mΩ above 3.2 MHz and 10 mΩ above 320 kHz. Said twice, and contradicted under Limitations *(Calculation)*
- **Wrong:** "A shunt is non-intrusive and does not break the circuit" → It goes in series, so the circuit must be opened. A clamp meter is the one that does not *(Reasoning)*

### 1. 

**Before**

> A dedicated shunt fixture—with connectors, binding posts, and known resistance values—makes current measurement fast and repeatable without modifying the circuit under test.

**After**

> A dedicated shunt fixture—with connectors, binding posts, and known resistance values—makes current measurement fast and repeatable.

### 2. Why Use a Shunt?

**Before**

> **Non-intrusive inline measurement:** Unlike a clamp meter, a shunt doesn't require the wire to be accessible or separated. Unlike breaking the circuit to insert a meter, a shunt can be permanently or semi-permanently installed.

**After**

> **Can stay in place:** A shunt goes in series, so the circuit has to be opened once to fit it, which a clamp meter avoids. After that it can stay installed, and measuring means only connecting to its sense terminals.

### 3. Why Use a Shunt?

**Before**

> A resistive shunt works from DC to beyond what your oscilloscope can measure.

**After**

> A resistive shunt works from DC up to the point where its own inductance takes over: with 5 nH, that is about 32 MHz for 1Ω, 3 MHz for 0.1Ω, and 0.3 MHz for 0.01Ω.

### 4. AC/Pulsed Current Waveforms

**Before**

> Connect oscilloscope to sense terminals

**After**

> Connect the oscilloscope to the sense terminals. With an ordinary probe, this is only safe if the shunt is in the ground return and the ground clip goes to the circuit-ground side (see Ground loops below)

### 5. Inrush Current Capture

**Before**

> Shunts respond instantly—no bandwidth limit from the sensing element.

**After**

> Shunts are fast enough for inrush, which usually lasts microseconds to milliseconds. On faster edges, shunt inductance shows up as false spikes.

### 6. Limitations

**Before**

> Meters handle this fine; oscilloscopes may need differential probes or isolated input.

**After**

> Handheld meters handle this fine within their voltage rating; oscilloscopes need a differential probe or an isolated input.

### 7. Limitations

**Before**

> Either measure high-side, use a differential probe, or use an isolated scope.

**After**

> An earthed supply does the same thing with only one clip on the wrong side. Moving the shunt to the high side makes it worse: the scope's ground clip then shorts the supply rail to earth. Use a differential probe or a scope with isolated inputs, and never float an ordinary scope by removing its earth. See [Isolation or Differential]({{< relref "/docs/measurement/safety-high-energy/isolation-differential" >}}).

### 8. In Practice

**Before**

> - When debugging switching supplies, the shunt + scope combination shows current waveform shape that you can't get any other way

**After**

> - When debugging switching supplies, the shunt + scope combination shows the current waveform shape, which otherwise takes a current probe

## Signal Injector

- [ ] Checked · [`content/docs/debugging/tools-and-fixtures/signal-injector.md`](../../content/docs/debugging/tools-and-fixtures/signal-injector.md)

**Why**

- **Unsafe:** "Clip the ground lead to the chassis" → On sets without a mains transformer the chassis can be live. The coupling capacitor has no voltage rating either *(Glossary, *Hot chassis*)*

### 1. Simple Blocking Oscillator

**Before**

> - 0.01µF capacitor (probe coupling)

**After**

> - 0.01µF capacitor (probe coupling), rated above the highest voltage in the equipment under test

### 2. IC-Based Design

**Before**

> - 0.01µF output coupling capacitor

**After**

> - 0.01µF output coupling capacitor, rated as above

### 3. Basic Procedure

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **The chassis may be live.** Some older radios and amplifiers have no mains transformer, and their chassis connects straight to one side of the mains. Clipping a ground lead to it puts mains on the injector and the hand holding it. Measure the chassis to earth with a meter before connecting. If it is live, or the set has no transformer, power it through an [isolation transformer]({{< relref "isolation-transformer" >}}).
>
> **The probe capacitor is the only barrier against high voltage.** Rate it above the highest voltage in the equipment (630V is a common choice for tube gear), and add a 10 kΩ or larger resistor in series.

### 4. Safety

**Before**

> - **Don't short bias points** — the coupling capacitor should block DC, but verify it's working (test the capacitor occasionally)

**After**

> - **Don't short bias points** — the coupling capacitor should block DC, but verify it's working (test the capacitor occasionally, at its working voltage)

## Signal Tracer

- [ ] Checked · [`content/docs/debugging/tools-and-fixtures/signal-tracer.md`](../../content/docs/debugging/tools-and-fixtures/signal-tracer.md)

**Why**

- **Unsafe:** "Clip the ground lead to circuit ground; blocks DC with a 0.1 µF capacitor" → Same two problems, and the page suggests headphones *(Glossary, *Hot chassis*; *Signal Present*)*
- **Wrong:** "A 1N5817 suits an RF probe" → It is a power diode with tens to over 100 pF: about 1 kΩ at 1 MHz, which swamps the circuit *([onsemi 1N5817](https://www.onsemi.com/download/data-sheet/pdf/1n5817-d.pdf), Fig. 10)*
- **Misleading:** "The RF probe traces from the antenna on" → A diode detector needs tens of millivolts or more. Antenna and early RF signals are far weaker *(Reasoning)*
- **Imprecise:** "Hears microvolt signals" → An LM386 at its maximum gain of 200 turns 100 µV into 0.05 mW *(Calculation)*
- **Imprecise:** "Start at the output and work back" → The table on the same page says input to output. Either works *(The page itself)*

### 1. How a Signal Tracer Works

**Before**

> The gain is high enough to hear microvolt-level signals from early preamp stages and sensitive enough to detect signal flow through RF circuits.

**After**

> The gain is high enough to hear millivolt-level signals from early preamp stages. A tracer built for it, with an extra preamp stage, can go lower.

### 2. Basic Tracing Procedure

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **The chassis may be live.** Some older radios and amplifiers have no mains transformer, and their chassis connects straight to one side of the mains. Clipping a ground lead to it puts mains on the tracer and whoever is holding it. Measure the chassis to earth with a meter before connecting. If it is live, or the set has no transformer, power it through an [isolation transformer]({{< relref "isolation-transformer" >}}).
>
> **The probe capacitor is the only barrier against high voltage.** Rate it above the highest voltage in the equipment (630V is a common choice for tube gear), and add a 100 kΩ resistor in series. Use a speaker, not headphones, on anything with high voltage.

### 3. RF Tracing

**Before**

> *(nothing)*

**After**

> Expect to lose the signal toward the antenna. The diode needs tens of millivolts or more to conduct, and signals at the antenna and RF amplifier are usually far weaker. Silence there doesn't prove a fault; inject a stronger signal instead.

### 4. Signal Tracer vs. Signal Injector

**Before**

> \| Signal Tracer \| Listens at each stage \| Input → Output (forward) \|

**After**

> \| Signal Tracer \| Listens at each stage \| Either way: input → output, or back from the output as in the procedure above \|

### 5. Simple Transistor Design

**Before**

> - Coupling capacitors (0.1µF input, 10µF interstage)

**After**

> - Coupling capacitors (0.1µF input, rated above the highest voltage in the equipment under test; 10µF interstage)

### 6. IC-Based Design

**Before**

> - Input coupling capacitor (0.1µF–1µF)

**After**

> - Input coupling capacitor (0.1µF), rated above the highest voltage in the equipment under test

### 7. IC-Based Design

**Before**

> *(nothing)*

**After**

> At the full 200×, 1mV in gives about 5mW in the speaker, so millivolt signals are clearly audible and microvolt ones need another stage in front.

### 8. RF Probe

**Before**

> - Germanium diode (1N34A) or Schottky diode (1N5817)

**After**

> - Germanium diode (1N34A) or small-signal Schottky diode (such as the BAT85 or 1N5711). A power Schottky like the 1N5817 has too much capacitance, on the order of 100pF, and loads the circuit

### 9. In Practice

**Before**

> - For vintage radio repair, the tracer is indispensable—you can trace a signal from antenna to speaker and find exactly where it stops

**After**

> - For vintage radio repair, the tracer is indispensable—you can trace a signal from the IF stages to the speaker and find exactly where it stops

## Failure Triage & First Response

- [ ] Checked · [`content/docs/debugging/triage-and-first-response.md`](../../content/docs/debugging/triage-and-first-response.md)

**Why**

- **Unsafe:** "Touch components "power off first!"" → Switched off is not discharged. Mains capacitors hold their charge after unplugging *(*Can I Probe Safely*)*

### 1. Five Senses Check

**Before**

> \| **Touch** \| Hot components (power off first!), loose connectors, cracked solder joints detectable by feel, board flex \|

**After**

> \| **Touch** \| Unplug and discharge first. Then: hot components, loose connectors, cracked solder joints detectable by feel, board flex \|

### 2. Five Senses Check

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **Switched off is not safe to touch.** Mains equipment has live parts until it is unplugged, and its capacitors can hold a lethal charge afterwards. Discharge them and measure before touching anything. If the circuit has to be running to tap or flex something, use an insulated stick, not fingers.

## ESD & Transient Protection Basics

- [ ] Checked · [`content/docs/measurement/safety-high-energy/esd-transient-protection.md`](../../content/docs/measurement/safety-high-energy/esd-transient-protection.md)

**Why**

- **Unsafe:** Never says not to wear a wrist strap around exposed high voltage. The [ESD Association](https://www.esda.org/esd-overview/esd-fundamentals/part-3-basic-esd-control-procedures-and-materials/) sets the limit at 250 V. Open since the pilot
- **Misleading:** "Unpowered ICs are more vulnerable because clamps have nowhere to send current" → On-chip protection is designed for unpowered parts *([Sandia ESD tutorial](https://www.osti.gov/servlets/purl/1596218))*
- **Imprecise:** "ESD lasts microseconds and carries microjoules" → HBM time constant is 150 ns; energy is 0.2 mJ at 2 kV and 11 mJ at 15 kV *(RC and ½CV² with the page's own HBM values)*

### 1. Caveats

**Before**

> *(nothing)*

**After**

> - **Never wear a wrist strap around exposed circuits of 250V or more** — the 1 MΩ resistor in the cord is typically rated for 250V, and the strap ties the wearer to ground, which makes a shock worse

## Post-Mortems & Lessons Learned

- [ ] Checked · [`content/docs/debugging/post-mortems.md`](../../content/docs/debugging/post-mortems.md)

**Why**

- **Wrong:** "An AMS1117 needs 0.1–0.5 Ω of output capacitor ESR" → The datasheet gives no such range. The owner confirmed that the example is invented, so it now uses an LM1117, which needs at least 10 µF and 0.3–22 Ω *([TI LM1117](https://www.ti.com/lit/ds/symlink/lm1117.pdf))*
- **Wrong:** "A bad output capacitor "always" shows as a low voltage" → Oscillation can also read high, or look normal on a DMM *(Reasoning)*

### 1. Example

**Before**

> *(nothing)*

**After**

> An invented case, to show the template filled in:

### 2. LDO output low under load

**Before**

> **Board/Circuit:** Custom sensor board, 3.3 V rail (AMS1117-3.3)

**After**

> **Board/Circuit:** Custom sensor board, 3.3 V rail (LM1117-3.3)

### 3. Root Cause

**Before**

> C12 (22 µF electrolytic on LDO output) had ESR of 15 Ω.

**After**

> C12 (22 µF electrolytic on LDO output) had dried out: 3 µF,

### 4. Root Cause

**Before**

> LDO requires < 0.5 Ω ESR for stability.

**After**

> ESR 45 Ω. LDO requires at least 10 µF and 0.3–22 Ω ESR.

### 5. How Found

**Before**

> Checked LDO datasheet — output cap ESR requirement: 0.1–0.5 Ω

**After**

> Checked LDO datasheet — output cap 10 µF minimum, ESR 0.3–22 Ω

### 6. How Found

**Before**

> Measured C12 ESR — 15 Ω.

**After**

> Measured C12 — 3 µF, ESR 45 Ω.

### 7. Fix

**Before**

> ESR measured 0.15 Ω.

**After**

> ESR measured 1.2 Ω.

### 8. Lesson

**Before**

> and always presents as "voltage too low."

**After**

> and often shows on a DMM as "voltage too low." It can
>
> also read high, or look normal.

## Amplifier Dummy Load

- [ ] Checked · [`content/docs/debugging/tools-and-fixtures/amplifier-dummy-load.md`](../../content/docs/debugging/tools-and-fixtures/amplifier-dummy-load.md)

**Why**

- **Wrong:** "100 W into 4 Ω per channel bridges to 400 W into 8 Ω" → 200 W into 8 Ω. 400 W needs 4 Ω, and then each channel drives 2 Ω *(Calculation)*
- **Misleading:** "Connect a scope across the load" → On a bridged output neither side is ground, and the clip shorts half the output stage *(*THD & Noise Floor*)*
- **Misleading:** "A resistor suits any amplifier" → Filterless Class D relies on the speaker's inductance, and its output needs a filter before the meter *([TI SLOA068](https://www.ti.com/lit/an/sloa068/sloa068.pdf))*
- **Misleading:** "A 55 W bulb is a 2–3 Ω load for quick tests" → Cold, it is about a tenth of that, near 0.3 Ω, which can trip or damage an amplifier *(Calculation)*

### 1. Rule 3: Keep It Resistive

**Before**

> *(nothing)*

**After**

> **Filterless Class D is the exception.** Small Class D chips without an output filter rely on the speaker's inductance to smooth the switching. A bare resistor gives false efficiency figures and can overheat the chip, so follow the datasheet, which usually asks for an inductor in series with the resistor. Measure through a low-pass filter, or the meter reads the switching as well as the audio.

### 2. The Halogen Bulb Trick

**Before**

> A 55 W H7 bulb presents roughly 2–3 Ω when hot.

**After**

> A 55 W H7 bulb presents roughly 3 Ω when hot, but only about 0.3 Ω when cold. That is close to a short at switch-on, and it can trip or damage an amplifier.

### 3. The Halogen Bulb Trick

**Before**

> Use only for quick smoke tests when a proper load isn't available.

**After**

> Use only for quick smoke tests when a proper load isn't available, on an amplifier with short-circuit protection, and bring the volume up slowly from zero.

### 4. Measuring Output Power

**Before**

> Connect scope or True RMS DMM across the load

**After**

> Connect a True RMS DMM or scope across the load. On a bridged or BTL output (most car amplifiers and Class D chips), neither terminal is ground, so an earthed scope clip shorts half the output stage. Use a differential probe, or two channels and CH1 − CH2 with both clips on circuit ground

### 5. Multi-Channel and Bridged Testing

**Before**

> The load sees doubled voltage, so power is roughly 4× per-channel power into double the impedance.

**After**

> The load sees doubled voltage, so power is roughly 4× the single-channel power into the same impedance, or 2× into double the impedance.

### 6. Multi-Channel and Bridged Testing

**Before**

> - If each channel is rated 100 W into 4 Ω, bridged mode delivers roughly 400 W into 8 Ω

**After**

> - If each channel is rated 100 W into 4 Ω, bridged mode delivers roughly 200 W into 8 Ω. Each channel then sees half the load, 4 Ω, which is what it is rated for
>
> - 400 W would need a 4 Ω load, and each channel would see 2 Ω. Only amplifiers rated for 2 Ω per channel can do that

## Capacitor Substitution Box

- [ ] Checked · [`content/docs/debugging/tools-and-fixtures/capacitor-substitution-box.md`](../../content/docs/debugging/tools-and-fixtures/capacitor-substitution-box.md)

**Why**

- **Wrong:** "A 4-decade box covers 10 pF to 11.11 µF in 10 pF steps" → That takes six decades. Four stop at about 0.1 µF *(Calculation)*
- **Wrong:** "Connect the box in parallel with the lifted lead and the trace" → It goes in place of the capacitor, across the two points it connected *(Reasoning)*
- **Misleading:** "Change values while the circuit runs" → The box keeps its charge, and switching a new capacitor onto a live node causes a surge *(Reasoning)*

### 1. How It Works

**Before**

> A 4-decade box might cover 10pF to 11.11µF in 10pF steps.

**After**

> A 4-decade box starting at 10pF reaches only about 0.1µF; covering 10pF to 11µF in 10pF steps takes six decades.

### 2. Basic Substitution

**Before**

> **Connect the substitution box** in parallel with the remaining lead and the disconnected trace

**After**

> **Connect the substitution box** in place of the capacitor, across the two points it was connected to. The suspect part must stay out of circuit, or the two values add

### 3. Basic Substitution

**Before**

> *(nothing)*

**After**

> **Change values with the power off where you can.** The box's capacitors keep their charge, so switching one onto a live node causes a current surge, and its terminals can stay live after the circuit is off. Low-voltage timing and filter circuits usually tolerate switching while running.

## Loopback Plugs

- [ ] Checked · [`content/docs/debugging/tools-and-fixtures/loopback-plugs.md`](../../content/docs/debugging/tools-and-fixtures/loopback-plugs.md)

**Why**

- **Wrong:** "Loopback checks the baud rate generator" → Both directions share one clock, so a wrong baud rate still passes *(Reasoning)*
- **Wrong:** "If loopback works, the hardware is functional" → Shared faults pass: baud rate, swapped TX and RX, weak levels at the far end *(Reasoning)*
- **Wrong:** "For audio loopback, join tip to ring" → That shorts left to right, or the two halves of a balanced output. Output must go to input *(Reasoning)*

### 1. 

**Before**

> If you send data out and receive it back correctly, you've verified that the transmitter, receiver, and their supporting circuitry all work.

**After**

> If you send data out and receive it back correctly, you've verified that the transmitter and receiver both run and agree with each other.

### 2. Why Loopback Testing Works

**Before**

> If loopback works, your hardware is functional.

**After**

> If it works, the local transmitter and receiver both run, but some local faults still pass, because both directions share them: a wrong baud rate, TX and RX swapped at the connector, or levels too weak to drive a long cable.

### 3. Audio (TRS / 1/4" / 3.5mm)

**Before**

> - **Stereo (TRS):** Connect tip (left) and ring (right) to sleeve (ground) through resistors, or loop tip to ring to test stereo channel routing
>
> - **Balanced (TRS):** Connect tip (hot) to ring (cold), leave sleeve grounded

**After**

> - **Stereo (TRS):** Run a cable from the output jack to the input jack: tip to tip (left), ring to ring (right), sleeve to sleeve (ground)
>
> - **Balanced (TRS):** The same, with tip as hot and ring as cold
>
> Don't join tip to ring on one plug. That shorts the left output to the right, or the two halves of a balanced output to each other. Turn down direct monitoring as well, or the loop can feed back.

### 4. Embedded UART Testing

**Before**

> This validates the UART peripheral, baud rate generator, and GPIO pin configuration

**After**

> This validates the UART peripheral, interrupts, and GPIO pin configuration. It doesn't check the baud rate: transmit and receive share one clock, so a wrong rate still passes. Measure a bit's width with a scope or logic analyzer for that

## Field Failure Modes by Component

- [ ] Checked · [`content/docs/debugging/component-field-failures.md`](../../content/docs/debugging/component-field-failures.md)

**Why**

- **Misleading:** "Brown residue by a capacitor: "it's leaking"" → Tan or brown glue used to hold large capacitors looks the same. Check before condemning the part *(Reasoning)*

### 1. Electrolytic Capacitors

**Before**

> \| Brown/orange residue on PCB near cap \| Leaking electrolyte \| Visual — it's leaking \| Replace cap, clean residue (it's corrosive), inspect nearby traces \|

**After**

> \| Brown/orange residue on PCB near cap \| Leaking electrolyte, or just glue \| Tan or brown adhesive is often used to hold large caps and looks similar. Check whether it comes from the cap's seal, and measure ESR \| Replace cap, clean residue (it's corrosive), inspect nearby traces \|

## Fault Isolation Strategies

- [ ] Checked · [`content/docs/debugging/fault-isolation.md`](../../content/docs/debugging/fault-isolation.md)

**Why**

- **Misleading:** "A bad signal at the midpoint means a fault in the first half" → The second half may be loading it down, and inside a feedback loop every node looks wrong *(Reasoning)*
- **Misleading:** "Tie an input high or low" → If something still drives that node, the two outputs fight and one can be damaged *(Reasoning)*
- **Misleading:** "Force a rail with a bench supply" → Omits disconnecting the board's own regulator, which can be back-fed, and setting a current limit *(Reasoning)*
- **Misleading:** "Probe the crystal with a scope; no clock means nothing works" → An ordinary probe can stop the crystal, and many chips run from an internal oscillator. Already right on *Clock Frequency* *([ST AN2867](https://www.st.com/resource/en/application_note/an2867-guidelines-for-oscillator-design-on-stm8afals-and-stm32-mcusmpus-stmicroelectronics.pdf): probe of 1 pF or less)*
- **Misleading:** "A continuity beep confirms the connection" → Low-value resistors, inductors and core rails beep too. The page also never says to remove power first *(Reasoning)*
- **Imprecise:** "SOT-23-5 and SOT-223 are 3-terminal devices" → Five and four terminals *(Package drawings)*

### 1. How It Works

**Before**

> *(nothing)*

**After**

> **Two cases break the rule.** A stage after the midpoint can load the signal down, so a bad reading doesn't always mean the fault is upstream: disconnect the second half and measure again. And inside a feedback loop, such as a power amplifier or a switching supply, one fault makes every node look wrong. Treat the whole loop as one block, or break the loop deliberately.

### 2. Forcing Known States

**Before**

> *(nothing)*

**After**

> **Before forcing a node, make sure nothing else is driving it.** Tying an active output high or low makes two outputs fight, and one can be damaged. Disconnect the driver, or go through a resistor of about 1 kΩ. Before powering a rail from a bench supply, disconnect the board's own regulator so it isn't back-fed, set the voltage before connecting, and set a current limit.

### 3. Step 1: Identify Power Rails

**Before**

> - Follow the input to voltage regulators — look for 3-terminal devices (SOT-223, TO-220, SOT-23-5) near the input, often with chunky capacitors on both sides

**After**

> - Follow the input to voltage regulators — look for small power packages (SOT-223, TO-220, SOT-23-5) near the input, often with chunky capacitors on both sides

### 4. Step 3: Identify Clocks and Crystals

**Before**

> - Probe the crystal/oscillator output with a scope. If the clock isn't running, nothing downstream will work.

**After**

> - Probe a buffered clock output or an oscillator module's output with a scope. Avoid the crystal's own pins: an ordinary 10x probe adds 10–15 pF, which can stop a healthy crystal, especially at 32.768 kHz. If the clock isn't running, little downstream will work, though many microcontrollers fall back to an internal oscillator.

### 5. Step 5: Signal Tracing With Continuity and Visual Routing

**Before**

> - **Continuity meter** — Set the DMM to continuity mode. […] A beep confirms the connection exists; silence rules it out

**After**

> - **Continuity meter** — Remove power and let capacitors discharge. Set the DMM to continuity mode. […] Silence rules out a direct connection. A beep usually confirms one, but low-value resistors, inductors, and processor core rails beep too, so check the resistance reading

## Decade Resistance Box

- [ ] Checked · [`content/docs/debugging/tools-and-fixtures/decade-resistance-box.md`](../../content/docs/debugging/tools-and-fixtures/decade-resistance-box.md)

**Why**

- **Misleading:** "Rotate through values to stand in for a pot" → The dials can pass through 0 Ω or go open between steps, which can destroy a biased stage *(Reasoning)*
- **Misleading:** "A decade box can simulate any sensor" → 0.1 Ω on a 350 Ω strain gauge is a jump of 143 microstrain. Switch resistance alone can shift a PT100 by 1 °C *(Calculation)*

### 1. Finding the Right Value

**Before**

> *(nothing)*

**After**

> **Add a fixed resistor in series** when a low value could do harm. Turning the dials can pass through 0Ω, or briefly go open between positions, and either can destroy a biased output stage. Where an open circuit is the dangerous case, change values with the power off. Most boxes are also for low voltage only: their terminals and clip leads are exposed.

### 2. Sensor Simulation

**Before**

> A decade box can simulate any sensor reading:

**After**

> A decade box can simulate many sensor readings:

### 3. Sensor Simulation

**Before**

> *(nothing)*

**After**

> **Limits:** A PT100 changes by about 0.39Ω per °C, so 0.1Ω per switch across four switches shifts the reading by about 1°C. Measure the box's actual resistance at the terminals instead of trusting the dials. Strain gauges change too little for this: a 0.1Ω step on a 350Ω gauge is a jump of about 140 microstrain. Use a bridge simulator or a large resistor in parallel with the gauge.

### 4. In Practice

**Before**

> - When a pot is suspected of being dirty or open, substitute a decade box and rotate through values to simulate pot rotation

**After**

> - When a pot is suspected of being dirty or open, substitute a decade box and step through values to simulate pot rotation, with a series resistor so it never reaches 0Ω

## Verification After Repair

- [ ] Checked · [`content/docs/debugging/verification-after-repair/_index.md`](../../content/docs/debugging/verification-after-repair/_index.md)

**Why**

- **Misleading:** "First power-up from a current-limited bench supply" → Does not apply to mains equipment, and the page offers nothing in its place. A limit just above normal draw can also stop a switching supply starting *(Reasoning)*
- **Imprecise:** "Device checklists are in "the sub-pages below"" → There are none *(The page itself)*

### 1. Verification After Repair

**Before**

> For device-specific verification plans — full checklists tailored to a particular type of DUT — see the sub-pages below.

**After**

> *(nothing)*

### 2. Current-Limited First Power-Up

**Before**

> *(nothing)*

**After**

> If a switching supply never starts, the limit may be too low rather than the board bad: these draw a brief extra current at startup. Raise the limit in small steps while watching the reading.
>
> **Mains equipment** can't run from a bench supply. Close it up as far as possible and use a [Dim Bulb Tester]({{< relref "/docs/debugging/tools-and-fixtures/dim-bulb-tester" >}}) for the first power-up. It limits fault current but doesn't protect against shock.
