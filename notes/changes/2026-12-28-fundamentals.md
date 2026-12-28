# Before and After: Fundamentals

141 changes on 40 pages, taken from git (`b6415de` to `fd53791`). Pages with an unsafe finding come first. Only the sentences that changed are shown; […] marks text left out. Tick a page once you have checked it.

**Why** lists the findings logged for the page in [model-review.md](../model-review.md), all sessions included.

## Watchdogs & Recovery

- [ ] Checked · [`content/docs/embedded/embedded-reality/watchdogs-and-recovery.md`](../../content/docs/embedded/embedded-reality/watchdogs-and-recovery.md)

**Why**

- **Unsafe:** "A crashed MCU cannot leave the heater on." The pin can freeze high, an SSR usually fails shorted, and contacts weld. A heater needs its own thermal cutout

### 1. Safe State Design

**Before**

> - **Heater control** -- The relay or SSR controlling a heating element is normally open. A crashed MCU cannot leave the heater on because the relay de-energizes when the drive signal drops

**After**

> - **Heater control** -- The relay or SSR controlling a heating element is normally open, so a reset or a power loss turns the heater off. That alone is not enough: a crashed MCU can freeze with the pin still high, an SSR usually fails shorted, and relay contacts can weld. A heater also needs a watchdog that forces the output off and an independent thermal cutout or thermal fuse in series with the element

## Thévenin & Norton Equivalents

- [ ] Checked · [`content/docs/fundamentals/circuit-analysis/thevenin-norton.md`](../../content/docs/fundamentals/circuit-analysis/thevenin-norton.md)

**Why**

- **Unsafe:** "To find the short-circuit current, "wire the terminals together"" → Fine on paper. On a battery or a large supply it can start a fire *(Reasoning)*
- **Misleading:** "Apply a test voltage and divide by the current" → Only right with the independent sources turned off first *(Reasoning)*
- **Misleading:** "Matched impedances matter in audio" → Modern audio drives a high input from a low output. Matching is for tube output transformers and long telephone lines *(Reasoning)*

### 1. Finding R_th

**Before**

> Find the short-circuit current I_sc at the terminals (wire the terminals together and calculate the current).

**After**

> Find the short-circuit current I_sc at the terminals, on paper: draw a wire across them and calculate the current.

### 2. Finding R_th

**Before**

> Method 3 (Test source): Apply a test voltage V_test at the terminals and calculate the resulting current I_test. Then R_th = V_test / I_test. (This is the standard approach when dependent sources are present, since they can't just be "turned off.")

**After**

> **Warning**
>
> **Don't do this to a real battery or power source.** A shorted battery can deliver hundreds of amps, and burn, vent, or catch fire. On the bench, use a known load and two voltage readings instead, as under *Output Impedance Measurement* below.
>
> Method 3 (Test source): Turn off all independent sources, as in Method 1. Apply a test voltage V_test at the terminals and calculate the resulting current I_test. Then R_th = V_test / I_test. (This is the standard approach when dependent sources are present, since they can't just be "turned off.")

### 3. Maximum Power Transfer

**Before**

> This is important in RF (50 Ω matching) and audio (impedance matching). It's generally NOT the goal in power delivery, where maximum efficiency (R_load >> R_th) is preferred over maximum power transfer.

**After**

> This is important in RF (50 Ω matching) and for tube amplifier output transformers. Modern audio works the other way: a low-impedance output drives a much higher input impedance, so nearly all the voltage arrives. It's also generally NOT the goal in power delivery, where maximum efficiency (R_load >> R_th) is preferred over maximum power transfer.

## Contactors

- [ ] Checked · [`content/docs/fundamentals/electromechanical-devices/contactors.md`](../../content/docs/fundamentals/electromechanical-devices/contactors.md)

**Why**

- **Unsafe:** "A contactor "is a circuit breaker that can be actuated remotely"" → It has no overcurrent protection and may not survive breaking a short. Needs a fuse or breaker upstream *(Reasoning)*
- **Unsafe:** "Direct-on-line: the contactor connects the motor directly to the supply" → Omits the overload relay. Without one a stalled motor burns. The page mentions none anywhere *([LM Photonics](https://www.lmphotonics.com/star_delta.htm))*
- **Unsafe:** "Lists welding and open contactors, but no isolation advice" → An open contactor is not a safe disconnect: contacts weld, and the coil and auxiliary circuits stay live *(Reasoning)*
- **Unsafe:** "Blowout magnets are used in DC contactors; suggested for batteries and EVs" → Many are polarized. Wired backwards they break far less: one is rated 600 A at 450 V forward, 300 A at 200 V reverse *([Panasonic EV relays](https://na.industrial.panasonic.com/products/relays-contactors/contactors/series/2800))*
- **Wrong:** "Star-delta uses two contactors, and closed transition adds a third" → Three: main, star and delta. Closed transition adds a fourth *([LM Photonics](https://www.lmphotonics.com/star_delta.htm))*
- **Misleading:** "Star starting cuts the current to a third" → It cuts the torque to a third as well, so a loaded motor may not start *([LM Photonics](https://www.lmphotonics.com/star_delta.htm))*

### 1. Contactors

**Before**

> If a relay is a light switch, a contactor is a circuit breaker that can be actuated remotely.

**After**

> If a relay is a light switch, a contactor is a heavy-duty switch that can be actuated remotely.
>
> **Warning**
>
> **A contactor is a switch. It is not a circuit breaker, and it is not a safe disconnect.** It doesn't detect overcurrent, and trying to break a short circuit can weld or destroy it, so it needs a fuse or breaker upstream. An open contactor doesn't make the load safe to work on either: contacts can weld shut, and the control and auxiliary circuits may still be live. Before touching anything, switch off and lock out an upstream disconnect, then measure that the circuit is dead.

### 2. Arc Suppression

**Before**

> Used in DC contactors where arcs are harder to extinguish (no zero crossing)

**After**

> Used in DC contactors where arcs are harder to extinguish (no zero crossing). DC contactors often use permanent magnets for this, which makes many of them **polarized**: the current has to flow in the marked direction. Wired backwards, the arc is pushed the wrong way and the breaking capacity drops sharply. One EV contactor is rated 600 A at 450 V forward but only 300 A at 200 V in reverse. Circuits that charge and discharge need a contactor rated for both directions

### 3. Direct-On-Line (DOL)

**Before**

> The contactor connects the motor directly to the supply.

**After**

> The contactor connects the motor directly to the supply, through an **overload relay** that trips when the motor draws too much current for too long. The overload relay is essential: a stalled motor without one will burn. Fuses or a breaker upstream cover short circuits.

### 4. Star-Delta Starting

**Before**

> Two contactors and a timer.

**After**

> Three contactors (main, star, and delta), a timer, and an overload relay. […] The starting torque also falls to about 1/3, so this suits motors that start lightly loaded.

### 5. Star-Delta Starting

**Before**

> The transition from star to delta is open — both contactors are briefly off while switching. […] Closed-transition starters (which briefly connect a resistor during the switchover) reduce this, at the cost of a third contactor.

**After**

> The transition from star to delta is open — the star and delta contactors are briefly both off while switching. They must be interlocked, because closing both shorts the supply. […] Closed-transition starters (which briefly connect a resistor during the switchover) reduce this, at the cost of a fourth contactor.

### 6. In Practice

**Before**

> - A contactor that works sometimes indicates marginal coil voltage — measure at the coil terminals during operation

**After**

> - A contactor that works sometimes indicates marginal coil voltage — measure at the coil terminals during operation, treating them as mains unless the coil is known to be low-voltage

## Relays

- [ ] Checked · [`content/docs/fundamentals/electromechanical-devices/relays.md`](../../content/docs/fundamentals/electromechanical-devices/relays.md)

**Why**

- **Unsafe:** ""Always" put a flyback diode on the coil" → On an AC coil the diode shorts every other half-cycle. AC coils need an RC snubber or varistor *(Reasoning)*
- **Unsafe:** "Solid-state relays: leakage "can be a problem for low-power loads"" → The load side is live while off, which is a shock hazard, and they usually fail shorted. Not a safe disconnect *([Omron SSR notes](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/2577/SSR%20Design%20Considerations.pdf) for the leakage; reasoning for the rest)*
- **Wrong:** "Milliohms, "not the tens of milliohms of a power MOSFET"" → Many power MOSFETs are below 5 mΩ, and a common relay is specified at up to 100 mΩ *([Omron G5LE](https://www.farnell.com/datasheets/2182434.pdf) for the relay)*
- **Misleading:** "No minimum current; "the contacts don't care what's flowing through them"" → Power contacts need a minimum load to stay clean, often around 100 mA at 5 V *([Omron G5LE](https://www.farnell.com/datasheets/2182434.pdf))*
- **Misleading:** "Drop-out is typically 25–50% of nominal" → The guaranteed figure is often only 10%, so a coil can hold in on a small leakage *([Omron G5LE](https://www.farnell.com/datasheets/2182434.pdf))*
- **Misleading:** "Use slow-blow fuses when switching inductive loads" → A fuse does nothing for contact arcing. A snubber or diode at the load does *(Reasoning)*

### 1. Why Relays Still Exist

**Before**

> Milliohms, not the tens of milliohms of a power MOSFET. No on-state voltage drop worth mentioning

**After**

> Typically milliohms to tens of milliohms, at any voltage rating. Large low-voltage MOSFETs now match or beat that, but high-voltage ones, triacs, and IGBTs don't

### 2. Why Relays Still Exist

**Before**

> No polarity, no minimum holding current, no gate charge. The contacts don't care what's flowing through them

**After**

> No polarity, no holding current, no gate charge. The one catch is a **minimum load**: power contacts need some current to keep themselves clean, often tens of milliamps or more. For small signals, use a relay with gold contacts

### 3. Coil Specifications

**Before**

> - **Drop-out voltage** — The voltage at which the relay releases (typically 25-50% of nominal).

**After**

> - **Drop-out voltage** — The voltage at which the relay releases (often 25-50% of nominal in practice, but many datasheets only guarantee release at about 10%). A small leakage current through the driver can therefore hold a relay in.

### 4. Driving from Microcontrollers

**Before**

> - **Flyback diode across the coil** — absolutely essential

**After**

> - **Flyback diode across the coil** — absolutely essential for a DC coil

### 5. The Flyback Diode

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **Never put a flyback diode across an AC coil.** It shorts the supply on every other half-cycle. AC coils use an RC snubber or a varistor instead.

### 6. Solid-State Relays (SSRs)

**Before**

> - Leakage current when off (a few mA for triac types) — this can be a problem for low-power loads that stay partially energized

**After**

> - Leakage current when off (a few mA for triac types) — this can be a problem for low-power loads that stay partially energized. It also means **the load side is live while the relay is off**
>
> - Usually fails shorted, so the load stays on

### 7. Solid-State Relays (SSRs)

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **No relay is a safe disconnect.** An SSR leaks enough to give a shock while off and usually fails on. Mechanical contacts can weld shut. Before working on the load, disconnect the supply upstream and measure that it is dead.

### 8. Tips

**Before**

> - Always use a flyback diode on the coil — omitting it is a time bomb

**After**

> - Always use a flyback diode on a DC coil — omitting it is a time bomb. AC coils need a snubber or varistor instead

### 9. Tips

**Before**

> - Use slow-blow fuses or add snubbers when switching inductive loads

**After**

> - Add a snubber (AC) or a flyback diode (DC) at the load when switching inductive loads. A fuse protects the wiring, not the contacts

### 10. Caveats

**Before**

> - Flyback diode is mandatory — Driving a relay coil without one is a time bomb.

**After**

> - Flyback diode is mandatory for DC coils — Driving one from a transistor without a diode is a time bomb.

## Energy, Fields & Loads

- [ ] Checked · [`content/docs/fundamentals/laws-first-principles/energy-and-loads.md`](../../content/docs/fundamentals/laws-first-principles/energy-and-loads.md)

**Why**

- **Unsafe:** "A "finger check" finds heat faster than measuring" → No condition. Mains heatsinks and cores can be live *(*Can I Probe Safely*)*

### 1. Tips

**Before**

> An IR thermometer or even a finger check narrows the search faster than voltage measurements in many cases.

**After**

> An IR thermometer or thermal camera narrows the search faster than voltage measurements in many cases. A finger is only for low-voltage circuits: in mains equipment, heatsinks and transformer cores can be live. See [Can I Probe This Safely?]({{< relref "/docs/measurement/safety-high-energy/can-i-probe-safely" >}}).

## Audible Noise: Whine, Hum & Buzz

- [ ] Checked · [`content/docs/fundamentals/magnetics-in-practice/audible-noise.md`](../../content/docs/fundamentals/magnetics-in-practice/audible-noise.md)

**Why**

- **Unsafe:** "Press on parts with a wooden stick or a plastic pen" → This is on running chargers and LED drivers, whose parts are at mains voltage *(Reasoning)*
- **Wrong:** "Amorphous and nanocrystalline metals have very low magnetostriction" → Iron-based amorphous, the transformer kind, is about 27 ppm, higher than silicon steel. Only cobalt-based and nanocrystalline are near zero *([Metglas](https://metglas.com/magnetic-materials/))*
- **Wrong:** "An overloaded transformer hums louder because the core is pushed harder" → Core flux is set by voltage and frequency, and falls slightly under load. The extra noise is from the windings *(Reasoning)*

### 1. Material Dependence

**Before**

> - **Amorphous and nanocrystalline metals:** Typically very low magnetostriction — one reason they're used in low-noise audio and measurement transformers

**After**

> - **Amorphous and nanocrystalline metals:** Depends on the alloy. Nanocrystalline and cobalt-based amorphous alloys are close to zero, one reason they're used in audio and measurement transformers. The iron-based amorphous metal used in power transformers is high (about 27 ppm), so those cores tend to be noisier than silicon steel

### 2. Normal Hum

**Before**

> An undersized or overloaded transformer hums louder

**After**

> A transformer run above its rated voltage, or below its rated frequency, hums louder

### 3. Abnormal Hum

**Before**

> - **Overload:** The transformer is being asked to deliver more current than designed for, pushing the core harder

**After**

> - **Overload:** The transformer is being asked to deliver more current than designed for. The core flux doesn't rise (voltage and frequency set it), but the force between the windings grows with current squared

### 4. Caveats

**Before**

> - "Coil whine" is not always the coil — Ceramic capacitors, ferrite beads, and even some MOSFET packages can produce audible noise in switching circuits. Isolate the source by touching components with a non-conductive probe (wooden stick, plastic pen) while listening — damping the vibration of the actual source reduces the noise

**After**

> **Warning**
>
> **Don't poke around inside a running charger, LED driver, or mains supply.** Much of it is at mains voltage or higher, and a pencil or a pen is not an insulated tool. The probe test below is for low-voltage circuits only. For mains equipment, keep the enclosure closed and compare how the sound changes with load.
>
> - "Coil whine" is not always the coil — Ceramic capacitors, ferrite beads, and even some MOSFET packages can produce audible noise in switching circuits. In a low-voltage circuit, isolate the source by touching components with a non-conductive probe (wooden stick, plastic pen) while listening — damping the vibration of the actual source reduces the noise

### 5. In Practice

**Before**

> - Touching an inductor with a non-conductive probe that reduces the noise confirms it as the source

**After**

> - Noise that drops when an inductor is pressed with a non-conductive probe (low-voltage circuits only) confirms it as the source

## Capacitors

- [ ] Checked · [`content/docs/fundamentals/passive-components/capacitors.md`](../../content/docs/fundamentals/passive-components/capacitors.md)

**Why**

- **Unsafe:** "Two capacitors in series double the voltage, "useful for AC mains work"" → Parts across the mains must be approved safety types (X or Y). Two ordinary ones are no substitute *([Vishay 28153](https://www.vishay.com/docs/28153/acfilmconnectionmains.pdf))*
- **Unsafe:** "Covers energy storage with no word about stored charge" → Large and high-voltage capacitors stay dangerous after power is off, and can partly recharge themselves *(Reasoning)*
- **Misleading:** "Identical capacitors in series share voltage equally" → At DC, leakage sets the split, and that varies even between identical parts. They need balancing resistors *(Reasoning)*

### 1. Energy Storage and Holdup

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **A capacitor stays charged after the power is off.** Large or high-voltage ones can give a lethal shock, and even a low-voltage bank can weld a screwdriver or burn. Discharge through a resistor, then measure before touching. Electrolytics can also partly recharge themselves after being discharged. See [Can I Probe This Safely?]({{< relref "/docs/measurement/safety-high-energy/can-i-probe-safely" >}}).

### 2. Caveats

**Before**

> - Capacitors in series halve the capacitance but double the voltage rating — Useful for AC mains work. But the voltage division is only equal if the capacitors are identical. Mismatched caps get unequal voltage sharing, and one might see more than its rating

**After**

> - Capacitors in series halve the capacitance but double the voltage rating — But the sharing is only equal for AC, with equal capacitances. At DC, leakage current decides the split, and that varies even between identical parts, so one might see more than its rating. Put equal resistors across each to balance them
>
> - Mains needs certified capacitors — Anything connected across the mains must be an X-class safety part, and anything from the mains to earth or to a touchable part must be Y-class. Two ordinary capacitors in series are not a substitute: a failure can cause a fire or put mains on the case

## Resistors

- [ ] Checked · [`content/docs/fundamentals/passive-components/resistors.md`](../../content/docs/fundamentals/passive-components/resistors.md)

**Why**

- **Unsafe:** "No mention of a maximum working voltage" → An 0805 is limited to 150 V whatever its power. On mains it can arc over *([Vishay CRCW](https://www.vishay.com/docs/20035/dcrcwe3.pdf))*
- **Wrong:** "Paralleled resistors with positive tempco run away" → They balance: the hotter one rises in value and takes less. Negative tempco is what runs away *(Calculation)*
- **Wrong:** "Tolerances add in series" → In ohms they do, in percent they don't: two 5% parts in series are still 5% *(Calculation)*
- **Wrong:** "Drifting resistance readings "on a powered circuit"" → Resistance cannot be measured with power on. *Measurement Basics* says so *(*Measurement Basics*)*

### 1. Ideal vs. Real

**Before**

> *(nothing)*

**After**

> - **Voltage rating** — Maximum working voltage, whatever the power. A standard 0805 chip is limited to 150 V, so a high-value resistor reaches its voltage limit long before its power limit. On mains or higher, use parts rated for it or several in series. Too much voltage can arc across the body

### 2. Series and Parallel: Beyond the Textbook

**Before**

> - **Tolerance stacking** — Series resistors: worst-case tolerances add. Parallel resistors: worst case is more complex but generally better than series stacking for matched pairs

**After**

> - **Tolerance stacking** — Combining resistors doesn't make the percentage worse: two 5% resistors, in series or in parallel, are still within 5% in the worst case, and usually closer. The errors in ohms do add in series

### 3. Series and Parallel: Beyond the Textbook

**Before**

> This can cause thermal runaway in extreme cases with PTC (positive temperature coefficient) types — the hotter one gets even hotter

**After**

> With a positive temperature coefficient this corrects itself: the hotter one rises in value and takes less of the power. With a negative one (NTC) it can run away — the hotter one takes more current and gets even hotter

### 4. Caveats

**Before**

> - Power derating — A 1/4 W resistor is rated at 25°C ambient. In a hot enclosure, it handles less.

**After**

> - Power derating — A 1/4 W resistor is usually rated up to 70°C ambient. Above that, it handles less.

### 5. In Practice

**Before**

> - Drifting resistance readings on a powered circuit often indicate thermal effects — the resistor is heating up and changing value

**After**

> - A voltage or current that drifts after power-up often indicates thermal effects — a resistor is heating up and changing value. Resistance itself can only be measured with the power off

## Transformers

- [ ] Checked · [`content/docs/fundamentals/passive-components/transformers.md`](../../content/docs/fundamentals/passive-components/transformers.md)

**Why**

- **Unsafe:** "Output too high from a CT: "check the burden resistor immediately"" → Sends the reader to a terminal that may be at kilovolts. The primary must be off first *(Reasoning)*
- **Unsafe:** "A 1500 V rating withstands that voltage between windings" → It is a test, usually for 60 seconds. For 1500 V the working voltage is about 220–250 V *([Coilcraft](https://www.coilcraft.com/getmedia/0a2a7ef0-3fd8-4823-a32e-92df227208b9/Doc1226_Hipot_Testing.pdf))*
- **Unsafe:** "Isolation is a property of transformers: "no DC path"" → Not autotransformers, including variacs, which share one winding *(*Variac*)*
- **Misleading:** "Leakage is why flyback transformers have a gapped core" → The gap is there to store energy. It does not reduce leakage *(Reasoning)*

### 1. Isolation

**Before**

> Isolation voltage ratings matter. A transformer rated for 1500 V isolation can withstand that voltage between windings without breakdown. Exceeding this in a fault condition can be catastrophic. Safety-rated transformers in mains equipment must meet specific creepage and clearance requirements.

**After**

> **Warning**
>
> **An autotransformer does not isolate.** It has a single winding shared by input and output, so its output is still connected to the mains. Variacs are autotransformers, and so are many step-up/step-down travel transformers.
>
> Isolation voltage ratings matter. A "1500 V isolation" figure is normally a short test voltage, applied for a minute or less. It is not what the transformer can hold off day after day. That is the working voltage, which is far lower: about 250 V is typical for a 1500 V test. Exceeding the rating in a fault condition can be catastrophic. Safety-rated transformers in mains equipment must meet specific creepage and clearance requirements.

### 2. Leakage Inductance

**Before**

> Leakage inductance is why switching power supply transformers need careful winding technique (interleaving, sandwich windings) and why flyback transformers are really coupled inductors with intentionally gapped cores.

**After**

> Leakage inductance is why switching power supply transformers need careful winding technique (interleaving, sandwich windings) and why flyback converters need a clamp. (The gap in a flyback transformer's core is there to store energy, and doesn't reduce leakage.)

### 3. In Practice

**Before**

> - A CT with abnormally high output indicates an open or high-resistance burden — check the burden resistor immediately

**After**

> - A CT with abnormally high output indicates an open or high-resistance burden. **Don't touch the secondary:** it can be at hundreds or thousands of volts. Switch off the primary current first, then check the burden resistor

## Protection & Clamping Devices

- [ ] Checked · [`content/docs/fundamentals/semiconductors/protection-and-clamping.md`](../../content/docs/fundamentals/semiconductors/protection-and-clamping.md)

**Why**

- **Unsafe:** "GDT for AC mains" → Across the line it keeps conducting mains current after the surge and burns. It needs a varistor in series *([GDTs in power circuits](https://mouser.com/pdfDocs/ApplicationofGasDischargeTubesinPowerCircuits_en.pdf))*
- **Unsafe:** "A MOV as the primary mains protector" → A worn one overheats and can catch fire. Needs a fuse and a thermal cutout *([IAEI](https://iaeimagazine.org/2004/march2004/metal-oxide-varistor-degradation/))*
- **Wrong:** "MOV clamping voltage creeps **upward**" → The varistor voltage falls and leakage rises, which is what overheats it *([IAEI](https://iaeimagazine.org/2004/march2004/metal-oxide-varistor-degradation/))*
- **Wrong:** "GDTs have a high arc voltage, 60–90 V" → The arc is 10–30 V. The higher figure is the glow stage before it *([GDTs in power circuits](https://mouser.com/pdfDocs/ApplicationofGasDischargeTubesinPowerCircuits_en.pdf), [CP Clare](https://hallaweb.jlab.org/tech/Detectors/public_html/manuals/data_sheets-manuals/A-C/C/cp_clare/SP_APNOT.PDF))*
- **Wrong:** "A TVS that fails open was worn out by small surges" → It normally fails short. Open means a very large pulse, or a short that then burned out *([Vishay, TVS failure modes](https://www.vishay.com/docs/88440/failurem.pdf))*
- **Misleading:** "Relay energy is lost in the flyback diode" → Mostly in the coil's own resistance: the diode drops 0.7 V against about 12 V *(Calculation)*

### 1. Catch Diodes and Flyback Protection

**Before**

> the flyback diode slows the release of the relay or solenoid because the stored energy must dissipate through the diode's forward resistance instead of instantly collapsing.

**After**

> the flyback diode slows the release of the relay or solenoid. The current keeps circulating through the diode, and the stored energy is lost mostly in the coil's own resistance, with only about 0.7 V across the diode to help it along.

### 2. MOVs (Metal Oxide Varistors)

**Before**

> - **Degradation** — MOV clamping voltage creeps upward with each surge; they wear out

**After**

> - **Degradation** — Each large surge damages an MOV a little. Its varistor voltage falls and its leakage rises, until it heats up on normal mains voltage

### 3. MOVs (Metal Oxide Varistors)

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **A worn or overloaded MOV can overheat and catch fire.** On mains, it needs a fuse upstream and a thermal cutout in contact with it, or a thermally protected MOV that has one built in.

### 4. Gas Discharge Tubes (GDTs)

**Before**

> - Have high arc voltage (60-90 V once conducting)
>
> - Require the surge current to drop below a holding value before extinguishing

**After**

> - Drop to a very low voltage once fully conducting (an arc of roughly 10-30 V, after a brief glow stage at a higher voltage)
>
> - Require the current to drop below a holding value before extinguishing
>
> **Warning**
>
> **Never put a GDT alone across the mains or a DC supply.** The supply can hold the arc on after the surge has passed, and that follow current burns the tube and the wiring. Put a varistor in series, which stops conducting once the surge is over. The only exceptions are GDTs specifically rated to interrupt it.

### 5. Selection by Application

**Before**

> - MOV as primary (high energy capacity)

**After**

> - MOV as primary (high energy capacity), with a fuse and thermal protection

### 6. Selection by Application

**Before**

> - GDT for extreme surge environments (lightning)

**After**

> - GDT for extreme surge environments (lightning), always in series with a varistor when connected to the line

### 7. Caveats

**Before**

> - **MOVs wear out** — Each surge degrades the MOV.

**After**

> - **MOVs wear out** — Each surge degrades the MOV, and a worn one is a fire risk.

### 8. In Practice

**Before**

> - A TVS that fails open is often a sign of repetitive lower-energy surges that fatigued the device

**After**

> - A TVS that has failed open usually saw a very large pulse, or failed short first and then burned out from the current that followed. It no longer protects anything, and nothing looks wrong in normal operation

## Thyristors & Latching Devices

- [ ] Checked · [`content/docs/fundamentals/semiconductors/thyristors.md`](../../content/docs/fundamentals/semiconductors/thyristors.md)

**Why**

- **Unsafe:** "A mains power control page with no warning" → An off triac leaks and is not a disconnect, the whole control circuit is at mains voltage, and the metal tab is live unless the part is an insulated type *([ST BTA16](https://www.st.com/resource/en/datasheet/bta16.pdf))*
- **Unsafe:** "Snubber: 100 Ω and 100 nF across the triac" → Does not say that the capacitor must be mains-rated (X2) and the resistor pulse-rated. It also passes about 5 mA at 120 V while off *(Calculation; [Vishay 28153](https://www.vishay.com/docs/28153/acfilmconnectionmains.pdf))*
- **Misleading:** "100 Ω to 1 kΩ from gate to cathode on sensitive-gate SCRs" → 100 Ω takes 7 mA, and these trigger at 200 µA or less. 1 kΩ is the usual value *([ST X02](https://www.st.com/resource/en/datasheet/x02.pdf))*

### 1. Thyristors & Latching Devices

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **In a mains circuit, everything around an SCR or triac is at mains voltage.** That includes the gate, the DIAC, and the timing parts and potentiometer. The metal tab is usually connected to MT2 (or the anode), so the heatsink is live too, unless the part is an insulated type. And an "off" triac is not a disconnect: it leaks, its snubber leaks more, and it can fail short. Unplug and measure before touching the circuit or the load. See [Can I Probe This Safely?]({{< relref "/docs/measurement/safety-high-energy/can-i-probe-safely" >}}).

### 2. Triggering

**Before**

> A resistor from gate to cathode (typically 100 Ω to 1 kΩ) shunts noise and improves noise immunity.

**After**

> A resistor from gate to cathode (typically 1 kΩ for a sensitive-gate part) shunts noise and improves noise immunity.

### 3. Commutation Problems

**Before**

> *(nothing)*

**After**

> On mains, the capacitor must be an X2 safety type, and the resistor must handle the voltage and the pulses. The snubber also passes current while the triac is off: about 5 mA at 120 V, 60 Hz with 100 nF.

### 4. Tips

**Before**

> - Add a gate-cathode resistor (100 Ω - 1 kΩ) to improve noise immunity on sensitive-gate SCRs

**After**

> - Add a gate-cathode resistor (about 1 kΩ) to improve noise immunity on sensitive-gate SCRs. Much lower, and it steals the trigger current: 100 Ω takes 7 mA, while these parts trigger at 200 µA or less

## Common-Mode vs Differential-Mode

- [ ] Checked · [`content/docs/fundamentals/signaling-models/common-mode-vs-differential-mode.md`](../../content/docs/fundamentals/signaling-models/common-mode-vs-differential-mode.md)

**Why**

- **Unsafe:** ""Connecting a scope probe between the two conductors" of a pair" → An ordinary probe's clip is earth, so it shorts one conductor *(*Oscilloscope*)*
- **Unsafe:** "Filter with Y-capacitors to ground and an X-capacitor across the line" → On mains these are approved safety parts, and the Y type needs a working earth *([Vishay 28153](https://www.vishay.com/docs/28153/acfilmconnectionmains.pdf))*
- **Wrong:** "Conversion = V_cm × (Z₁−Z₂)/(Z₁+Z₂)" → Ignores the receiver. For 300 and 310 Ω into 20 kΩ it gives −36 dB; the real figure is −66 dB *(Calculation)*
- **Misleading:** "If a ferrite does nothing, the noise is differential" → It may also have too little impedance at that frequency, or be in the wrong place *(Reasoning)*
- **Imprecise:** "100 dB at DC, 60 dB at 1 kHz, 40 dB at 100 kHz" → Does not follow the 20 dB per decade in the sentence before, or the table below *(Calculation)*

### 1. Why CMRR Is Finite

**Before**

> An amp with 100 dB CMRR at DC might have only 60 dB at 1 kHz and 40 dB at 100 kHz.

**After**

> An amp with 100 dB CMRR at DC might have only 80 dB at 1 kHz and 40 dB at 100 kHz.

### 2. How Imbalance Converts Common-Mode to Differential-Mode

**Before**

> <TR><TD BGCOLOR="#3e5a3e"><FONT COLOR="#88cc88"> V_dm = Vcm × (Z₁−Z₂)/(Z₁+Z₂) </FONT></TD></TR>

**After**

> <TR><TD BGCOLOR="#3e5a3e"><FONT COLOR="#88cc88"> V_dm ≈ Vcm × (Z₁−Z₂)/Zin </FONT></TD></TR>

### 3. How Imbalance Converts Common-Mode to Differential-Mode

**Before**

> *(nothing)*

**After**

> Here Z₁ and Z₂ are the impedances in series with each conductor, and Zin is each receiver input's impedance to ground. A 10 Ω mismatch into 20 kΩ inputs converts about 1/2000 of the common-mode voltage (−66 dB). This is why a high input impedance helps: it makes the same mismatch matter less.

### 4. Filtering: Common-Mode and Differential-Mode Are Filtered Differently

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **On mains, these must be certified safety capacitors.** X-class goes across the line, Y-class from line to ground. Y-capacitors also pass a small leakage current into the ground wire, so equipment that uses them needs a working safety earth: without it, the metal case floats up to a voltage that can be felt.

### 5. Tips

**Before**

> - **If adding a ferrite clamp to a cable has no effect, the noise is likely differential-mode.** Ferrites only attenuate common-mode current; differential currents cancel in the core and pass through unimpeded. A ferrite that does nothing is diagnostic information, not a failed fix

**After**

> - **If adding a ferrite clamp to a cable has no effect, the noise may be differential-mode.** Ferrites only attenuate common-mode current; differential currents cancel in the core and pass through unimpeded. First rule out the other causes: too little impedance at the noise frequency (try several turns, or another material), or a clamp too far from the source. A current probe around the whole cable settles it

### 6. Caveats

**Before**

> - **Common-mode noise is invisible to a standard oscilloscope measurement.** Connecting a scope probe between the two conductors of a differential pair measures differential-mode voltage only. To see common-mode voltage, measure each conductor individually against earth ground, or use a current probe clamped around both conductors (any current the probe reads is common-mode)

**After**

> - **Common-mode noise is invisible to a standard oscilloscope measurement.** A differential probe across the pair shows the differential-mode voltage only. (Don't use an ordinary probe for this: its ground clip is connected to earth and would short one of the conductors.) To see common-mode voltage, measure each conductor individually against earth ground, or use a current probe clamped around both conductors (any current the probe reads is common-mode)

## Go & Return Paths

- [ ] Checked · [`content/docs/fundamentals/signaling-models/go-and-return-paths.md`](../../content/docs/fundamentals/signaling-models/go-and-return-paths.md)

**Why**

- **Unsafe:** "Never split the ground plane" → One exception is missing: a mains isolation barrier must have no copper across it *(Reasoning)*
- **Misleading:** "Radiation and pickup both scale with area and frequency squared" → Radiated field does. Induced pickup scales with area and frequency *(Calculation)*

### 1. The Loop Area Determines Noise

**Before**

> It radiates energy proportional to the loop area and the frequency squared, and it picks up external noise proportional to the same parameters.

**After**

> The field it radiates is proportional to the loop area and the frequency squared. The noise voltage it picks up from a magnetic field is proportional to the loop area and the frequency.

### 2. Why Splitting Grounds Breaks Signals

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **A safety isolation barrier is the exception.** Between mains and low-voltage circuits, the ground plane must stop on each side, with no copper on any layer across the gap. Bridging it with a plane, or with a component not rated for the job, can put mains on the low-voltage side.

## Reference Planes & Grounds

- [ ] Checked · [`content/docs/fundamentals/signaling-models/reference-planes-and-grounds.md`](../../content/docs/fundamentals/signaling-models/reference-planes-and-grounds.md)

**Why**

- **Unsafe:** "A scope on batteries or "with an isolation adapter" has no constraint" → Its metal parts and every clip rise to whatever the clip touches. Only insulated, rated inputs are safe. Said twice *(*Isolation or Differential*)*
- **Wrong:** "Draws chassis ground as three equal lines" → That is not a standard symbol. Chassis is one line with slanted strokes *([IEEE 315 symbols, on Wikipedia](https://en.wikipedia.org/wiki/Ground_(electricity)))*
- **Misleading:** "Use "isolation transformers" for noise" → Means signal transformers. A mains one that lifts the earth is the very thing the bullet warns against *(Reasoning)*

### 1. Floating vs Earth-Referenced Systems

**Before**

> \| **Measurement** \| Can measure across any two points without constraint \| One probe terminal is always at earth potential \|

**After**

> \| **Measurement** \| Not tied to earth, but the instrument's exposed metal takes on the voltage of whatever its common touches \| One probe terminal is always at earth potential \|

### 2. Floating vs Earth-Referenced Systems

**Before**

> **Why it matters for measurement:** An earth-referenced oscilloscope has its ground clip tied to earth through the power cord. Connecting the ground clip to anything other than circuit ground creates a short through earth. A floating oscilloscope (battery-powered, or with an isolation adapter) doesn't have this constraint. Understanding whether the instruments on the bench are floating or earth-referenced prevents the most common source of accidental shorts during measurement.

**After**

> **Why it matters for measurement:** An earth-referenced oscilloscope has its ground clip tied to earth through the power cord. Connecting the ground clip to anything other than circuit ground creates a short through earth. A battery-powered oscilloscope with insulated, rated inputs doesn't have this constraint, up to its voltage rating.
>
> **Warning**
>
> **Floating an ordinary scope doesn't make it safe.** On an isolation transformer, or with the earth pin defeated, its case, connectors, and every other ground clip rise to the voltage the clip touches. Use a differential probe instead. See [Isolation or Differential]({{< relref "/docs/measurement/safety-high-energy/isolation-differential" >}}).
>
> Understanding whether the instruments on the bench are floating or earth-referenced prevents the most common source of accidental shorts during measurement.

### 3. The Ground Symbol in Schematics

**Before**

> <line x1="-30" y1="52" x2="30" y2="52" stroke="#cccc88" stroke-width="2.5"/>
>
> <line x1="-30" y1="64" x2="30" y2="64" stroke="#cccc88" stroke-width="2.5"/>

**After**

> <line x1="-30" y1="40" x2="-42" y2="62" stroke="#cccc88" stroke-width="2.5"/>
>
> <line x1="0" y1="40" x2="-12" y2="62" stroke="#cccc88" stroke-width="2.5"/>
>
> <line x1="30" y1="40" x2="18" y2="62" stroke="#cccc88" stroke-width="2.5"/>

### 4. Caveats

**Before**

> The correct solutions are balanced connections, isolation transformers, or differential measurement — approaches that address noise without compromising the safety path

**After**

> The correct solutions are balanced connections, signal isolation transformers (in the audio or data line, not in the mains feed), or differential measurement — approaches that address noise without compromising the safety path

### 5. Caveats

**Before**

> A differential probe or battery-powered isolated scope eliminates the risk entirely.

**After**

> A differential probe, or a scope with isolated and insulated inputs, avoids it, within its rated voltage.

## Thermal Reality

- [ ] Checked · [`content/docs/fundamentals/thermal-reality.md`](../../content/docs/fundamentals/thermal-reality.md)

**Why**

- **Unsafe:** "Judge temperature by touch, and by what burns "immediately on contact"" → No warning about live parts, and it describes a burn as a test *(*Can I Probe Safely*)*
- **Wrong:** "A ¼ W resistor is rated at 25 °C" → Usually 70 °C. Also on *Resistors* *([Vishay CRCW](https://www.vishay.com/docs/20035/dcrcwe3.pdf))*
- **Wrong:** "At 100 °C it can handle about 100 mW" → 160 mW, on the page's own derating line from 70 to 155 °C *(Calculation)*
- **Wrong:** "Thermal ratings often assume some airflow" → The usual junction-to-ambient figure is measured in still air, on a standard test board that is often better than the real one *([TI SPRA953](https://ti.com/lit/SPRA953))*
- **Misleading:** "Electrolytic life halves for every 10 °C above the rated temperature" → Reads as if running above the rating were allowed. The rule works downward: life doubles for every 10 °C below *(Reasoning)*

### 1. Dissipation Ratings and What They Mean

**Before**

> A component's power rating specifies the maximum continuous power it can dissipate without exceeding its maximum junction or body temperature — **at a specified ambient temperature**, usually 25°C.

**After**

> A component's power rating specifies the maximum continuous power it can dissipate without exceeding its maximum junction or body temperature — **at a specified temperature**, usually 25°C for semiconductors and 70°C ambient for resistors.

### 2. Dissipation Ratings and What They Mean

**Before**

> - A 1/4 W resistor can dissipate 250 mW at 25°C ambient

**After**

> - A 1/4 W resistor can dissipate 250 mW up to 70°C ambient

### 3. Derating

**Before**

> Most datasheets include a derating curve showing how the power rating drops linearly from the rated value at 25°C to zero at the maximum temperature.

**After**

> Most datasheets include a derating curve showing how the power rating drops linearly from the rated value at the rating temperature (25°C or 70°C) to zero at the maximum temperature.

### 4. Derating

**Before**

> At 100°C ambient, it can only handle about 100 mW.

**After**

> At 100°C ambient, it can only handle about 160 mW.

### 5. Quiet Failures Before Spectacular Ones

**Before**

> Lifetime halves for every 10°C rise above the rated temperature

**After**

> The rated life applies at the rated temperature. As a rule of thumb it doubles for every 10°C cooler, so every 10°C of extra heat halves it. Running above the rating isn't allowed at all

### 6. Caveats

**Before**

> - Still air vs. forced air — Datasheet ratings often assume some airflow. In a sealed enclosure with no fan, thermal resistance is much higher than the datasheet value

**After**

> - Test board vs. real board — The usual θ_JA figure is measured in still air, on a standard test board that is often better at spreading heat than a real one. On a small board, or in a sealed enclosure where the air itself heats up, the real thermal resistance can be much higher

### 7. In Practice

**Before**

> - A component too hot to touch comfortably is above ~60°C — investigate the power path

**After**

> - A component above about 60°C, too hot to keep a finger on, is worth a look — investigate the power path. Many power parts run hotter than that by design, so compare against the datasheet limit

### 8. In Practice

**Before**

> - Burning immediately on contact indicates 70-80°C or higher — likely approaching or exceeding limits

**After**

> - Measure temperature with a thermal camera, IR thermometer, or thermocouple rather than by touch. In mains equipment, heatsinks and tabs can be live, and a failing part can burn skin instantly. See [Can I Probe This Safely?]({{< relref "/docs/measurement/safety-high-energy/can-i-probe-safely" >}})

## 📖 Glossary

- [ ] Checked · [`content/docs/glossary.md`](../../content/docs/glossary.md)

**Why**

- **Unsafe:** Isolation transformer: same omission, that a scope clip earths the circuit again

### 1. I

**Before**

> Critical in RF and audio systems.

**After**

> Critical in RF; most modern audio uses a low output impedance into a high input impedance instead.

## Frequency-Dependent Behavior

- [ ] Checked · [`content/docs/fundamentals/ac-impedance/frequency-dependent-behavior.md`](../../content/docs/fundamentals/ac-impedance/frequency-dependent-behavior.md)

**Why**

- **Wrong:** "Two 100 nF caps in parallel have half the ESR and ESL, "with the same total capacitance"" → They add up to 200 nF. The fair comparison is with one 200 nF part *(Calculation)*
- **Wrong:** "A 10 µF electrolytic has its minimum at 50 kHz and is fully inductive at 10 MHz" → With 10 nH its resonance is near 500 kHz. With 2 Ω of ESR the impedance is flat from about 8 kHz to 30 MHz, so ESR limits it, not inductance *(Calculation)*
- **Imprecise:** "100 nF in 0805 resonates at 20–30 MHz" → That needs 0.3–0.6 nH. With 0.5–1 nH it is 16–23 MHz *(Calculation)*
- **Imprecise:** "1 ns edges contain energy into the GHz range" → The knee is 350–500 MHz. Beyond it the content falls quickly *(Calculation)*

### 1. Self-Resonant Frequency (SRF)

**Before**

> SRF around 20-30 MHz

**After**

> SRF around 15-25 MHz

### 2. Why "10 µF" Isn't 10 µF Everywhere

**Before**

> A 10 µF electrolytic might have minimum impedance around 50 kHz. At 10 MHz, it's fully inductive and essentially useless as a capacitor.

**After**

> A 10 µF aluminum electrolytic stops acting like a capacitor above roughly 10 kHz, where its ESR takes over. From there to tens of megahertz it behaves like a resistor of an ohm or two, and beyond that like an inductor. Instead of a sharp V, its curve is a wide, flat-bottomed U.

### 3. Signal Integrity

**Before**

> A bypass cap that's fine for a 10 MHz clock might be useless for the 1 ns edges on that same clock (which contain energy into the GHz range).

**After**

> A bypass cap that's fine for a 10 MHz clock might be useless for the 1 ns edges on that same clock (which contain strong content up to about 350-500 MHz).

### 4. Tips

**Before**

> - **Parallel capacitors of the same value beat a single larger cap for high-frequency performance** — Two 100 nF caps in parallel have half the ESR and half the ESL of a single one, with the same total capacitance. The SRF stays roughly the same but the impedance minimum is lower

**After**

> - **Parallel capacitors of the same value beat a single larger cap for high-frequency performance** — Two 100 nF caps in parallel give 200 nF with half the ESR and half the ESL of one of them. Their SRF stays that of a single 100 nF part, while a single 200 nF cap in the same package has a lower SRF and a higher impedance above it

## Resonance & Q Factor

- [ ] Checked · [`content/docs/fundamentals/ac-impedance/resonance-and-q.md`](../../content/docs/fundamentals/ac-impedance/resonance-and-q.md)

**Why**

- **Wrong:** "Q below 1 is overdamped, and Q of 0.5 to 1 is critically damped to underdamped" → The two ranges overlap. Overdamped is below 0.5, and critical damping is exactly 0.5 *(Calculation)*
- **Wrong:** "Quartz crystals have a Q of 100 to 1000+" → 10,000 to over 100,000, as the same page says further down *(The page itself)*
- **Misleading:** "A small resistor in series with L, "or parallel with a capacitor", damps ringing" → A small resistor across the capacitor shorts out the DC. It needs to be near √(L/C), with a blocking capacitor in series *(Reasoning)*
- **Misleading:** "Crystals run at one resonance or the other, chosen by "series vs. parallel cut"" → Most below 30 MHz run between the two, set by the load capacitance. The cut (AT, for example) is something else *([Wikipedia, crystal oscillator](https://en.wikipedia.org/wiki/Crystal_oscillator))*

### 1. What Q Values Mean in Practice

**Before**

> - **Q < 1** — Overdamped.

**After**

> - **Q < 0.5** — Overdamped.

### 2. What Q Values Mean in Practice

**Before**

> - **Q = 0.5 to 1** — Critically damped to slightly underdamped. Often the design target for maximally flat (Butterworth) filter responses

**After**

> - **Q = 0.5 to 1** — Critically damped (exactly 0.5) to slightly underdamped. Often the design target: a maximally flat (Butterworth) second-order filter has Q = 0.707

### 3. What Q Values Mean in Practice

**Before**

> - **Q = 100 to 1000+** — High Q. Quartz crystals, ceramic resonators, cavity resonators.

**After**

> - **Q = 100 to several thousand** — High Q. Good air-core RF coils, ceramic resonators, cavity resonators.

### 4. What Q Values Mean in Practice

**Before**

> Found in high-quality quartz crystals used for frequency standards and precision oscillators

**After**

> Found in quartz crystals, with the best ones used for frequency standards and precision oscillators

### 5. Crystal Operation

**Before**

> Crystal oscillator circuits are designed to operate at one or the other, and the crystal specification (series vs. parallel cut) must match the circuit type.

**After**

> Oscillators below about 30 MHz usually run between the two, where the crystal looks inductive, and the load capacitance sets the exact frequency. Others run at series resonance. The crystal specification (series resonant, or parallel resonant with a stated load capacitance) must match the circuit type.

### 6. Tips

**Before**

> - **Damping resistors kill unwanted resonance** — A small resistor in series with an inductor (or parallel with a capacitor) lowers Q and suppresses ringing.

**After**

> - **Damping resistors kill unwanted resonance** — A small resistor in series with the inductor lowers Q and suppresses ringing. So does a resistor across the capacitor, but that one has to be near the ringing impedance √(L/C), usually with a larger capacitor in series so it doesn't load the DC.

## Voltage Dividers & Loading

- [ ] Checked · [`content/docs/fundamentals/circuit-analysis/voltage-dividers-and-loading.md`](../../content/docs/fundamentals/circuit-analysis/voltage-dividers-and-loading.md)

**Why**

- **Wrong:** "Thermal noise sets a "lower limit on bandwidth"" → Noise grows with bandwidth, so it sets an upper limit *(Calculation)*
- **Misleading:** "Rule of thumb: "approximately R2 if R2 << R1 isn't true"" → Garbled. The output resistance is about R2 when R2 **is** much smaller than R1 *(Calculation)*

### 1. The Rule of Thumb

**Before**

> The load should be at least 10× the divider's output impedance (R1 \|\| R2, or approximately R2 if R2 << R1 isn't true, the Thévenin output resistance is R1 \|\| R2) for the loading error to be under about 10%.

**After**

> The load should be at least 10× the divider's output impedance (R1 \|\| R2, which is approximately R2 when R2 is much smaller than R1) for the loading error to be under about 10%.

### 2. Caveats

**Before**

> In precision or low-noise circuits, this sets a practical lower limit on bandwidth or an upper limit on impedance

**After**

> In precision or low-noise circuits, this sets a practical upper limit on bandwidth, on impedance, or on both

## Speakers & Buzzers

- [ ] Checked · [`content/docs/fundamentals/electromechanical-devices/speakers-and-buzzers.md`](../../content/docs/fundamentals/electromechanical-devices/speakers-and-buzzers.md)

**Why**

- **Wrong:** "A piezo draws microamps at audio frequencies" → 20 nF at 4 kHz and 5 V draws 2.5 mA *(Calculation)*
- **Misleading:** "The speaker is part of a Class D amplifier's filter" → Only in filterless designs with short leads. Above about 10 W an LC filter is needed *([TI SLOA119](https://www.ti.com/lit/an/sloa119b/sloa119b.pdf))*
- **Misleading:** "Switch a speaker between supply and ground with a transistor" → Puts DC through it: 3 W in 8 Ω at 5 V if the pin sticks on. Also needs a diode. The page warns about DC elsewhere *(Calculation)*
- **Misleading:** "Electromagnetic buzzers need "just DC"" → Only the kind with a built-in oscillator. The plain kind needs a driven signal and a flyback diode *(Reasoning)*

### 1. Driving Speakers

**Before**

> **Class D amplifiers** drive speakers with a high-frequency PWM signal that's filtered by the speaker's inductance. The speaker itself acts as part of the low-pass filter.

**After**

> **Class D amplifiers** drive speakers with a high-frequency PWM signal. Most use an LC filter between the amplifier and the speaker. Low-power "filterless" designs, with short speaker leads, rely on the speaker's own inductance instead.

### 2. Small Speakers and Microcontroller Audio

**Before**

> - A basic transistor driver (NPN or MOSFET) switching a speaker between supply and ground produces louder output

**After**

> - A basic transistor driver (NPN or MOSFET) switching a speaker between supply and ground produces louder output. Put a capacitor in series, or make sure the pin rests in the off state: 5 V across 8 Ω is 3 W of DC, enough to burn out a small speaker. A speaker connected directly to the switch also needs a flyback diode

### 3. Electromagnetic Buzzers

**Before**

> - Simpler drive than piezo (just DC — the mechanism self-oscillates, or contains an internal oscillator)

**After**

> - The active kind needs only DC, because it contains an oscillator or interrupts itself. The passive kind is just a coil and diaphragm: it needs a square wave near its resonant frequency, a transistor, and a flyback diode

### 4. Electromagnetic Buzzers

**Before**

> - Lower impedance than piezo — draws more current (tens of mA vs. the microamps a piezo draws at audio frequencies)

**After**

> - Lower impedance than piezo — draws more current (tens of mA, vs. a few mA at most for a small piezo at a few volts)

## Inrush Current & Startup Stress

- [ ] Checked · [`content/docs/fundamentals/magnetics-in-practice/inrush-current.md`](../../content/docs/fundamentals/magnetics-in-practice/inrush-current.md)

**Why**

- **Wrong:** "The first peak reaches remanence plus normal flux, 1.6–1.8×" → Starting at a zero crossing adds twice the normal peak: 2.6–2.8×. Integrated over one cycle to check *(Calculation)*
- **Wrong:** "An inductor ramping to 3 A through 4 Ω can briefly go past its final current" → A plain RL circuit never overshoots. That takes a capacitor *(Calculation)*
- **Misleading:** "Switching at the voltage peak avoids adding to the remanence" → The residual flux still offsets it: 1.7× instead of 2.7× *(Calculation)*
- **Misleading:** "An NTC "takes seconds to cool down"" → 30 seconds to two minutes. It also runs very hot in normal use, which the page omits *([TDK](https://www.tdk-electronics.tdk.com/download/2982800/f5be4fca9d1f66204de9cf37891e5265/ntc-thermistors-icl-an.pdf))*
- **Misleading:** "2 A equipment may need a 3 A or 5 A slow-blow fuse" → True for a designer. Someone repairing must fit only the marked type and rating *(Reasoning)*

### 1. Transformer Core Saturation on First Half-Cycle

**Before**

> Power is reapplied at a voltage zero-crossing — this means the voltage integral (which determines flux) drives the core through a full half-cycle swing from the residual point

**After**

> Power is reapplied at a voltage zero-crossing — this means the voltage integral (which determines flux) drives the core through a full half-cycle swing from the residual point. That swing is twice the normal peak, because in steady state it runs from −B_normal to +B_normal

### 2. Transformer Core Saturation on First Half-Cycle

**Before**

> The resulting flux reaches B_remanent + B_normal — potentially 1.6× to 1.8× the normal peak flux

**After**

> The flux would have to reach B_remanent + 2 × B_normal — up to about 2.6× to 2.8× the normal peak flux

### 3. Inductor with DC Bias Applied Suddenly

**Before**

> But during that ramp, the inductor's peak current may briefly exceed its saturation rating, momentarily collapsing the inductance and causing a further current spike.

**After**

> With only resistance in the circuit, the current never goes past that final value. The trouble comes when the final value is above the saturation rating, or when there is a capacitor on the far side: an LC circuit does overshoot, and the current that charges the capacitor can saturate the inductor on the way.

### 4. Fuses

**Before**

> Equipment designed for a 2 A steady-state draw might need a 3 A or 5 A slow-blow fuse to survive inrush.

**After**

> A designer might choose a 3 A slow-blow fuse for a 2 A steady-state draw, provided the wiring and everything downstream are rated for it. When repairing something, that choice has already been made: fit only the type and rating marked on the equipment.

### 5. NTC Thermistors

**Before**

> - The NTC has thermal mass, so it takes seconds to cool down. Rapid power cycling defeats the protection

**After**

> - The NTC has thermal mass, so it takes roughly 30 seconds to two minutes to cool down. Rapid power cycling defeats the protection
>
> - It works by running hot, often well above 100°C, so it needs clearance from other parts and must not be touched

### 6. Phase-Controlled Switching

**Before**

> For large transformers (industrial equipment, audio amplifiers with large toroidal transformers), phase-controlled switching applies power at the optimal point in the AC cycle — the voltage peak, where the resulting flux starts at zero and doesn't add to the remanence. This eliminates the worst-case flux doubling scenario.

**After**

> For large transformers (industrial equipment, audio amplifiers with large toroidal transformers), phase-controlled switching applies power at the optimal point in the AC cycle — the voltage peak, where the flux swing is the normal one instead of twice that. This eliminates the worst-case flux doubling. Any remanence still offsets the flux, so the best controllers also account for how the transformer was last switched off. Switching at the zero crossing, as many solid-state relays do, is the worst choice for a transformer.

## Saturation in Practice

- [ ] Checked · [`content/docs/fundamentals/magnetics-in-practice/saturation.md`](../../content/docs/fundamentals/magnetics-in-practice/saturation.md)

**Why**

- **Wrong:** "Laminated steel saturates at 1.0–1.5 T" → 1.6–2.2 T for transformer steel *([Wikipedia, saturation](https://en.wikipedia.org/wiki/Saturation_(magnetic)))*

### 1. What Saturation Actually Is

**Before**

> Saturation occurs when B reaches the material's B_sat — typically 300–500 mT for ferrites and 1.0–1.5 T for powdered iron and laminated steel.

**After**

> Saturation occurs when B reaches the material's B_sat — typically 300–500 mT for ferrites about 1.0–1.5 T for powdered iron, and 1.6–2.2 T for laminated transformer steel.

## Selecting Magnetics by Application

- [ ] Checked · [`content/docs/fundamentals/magnetics-in-practice/selection-guide.md`](../../content/docs/fundamentals/magnetics-in-practice/selection-guide.md)

**Why**

- **Wrong:** "Worst case is maximum input for a boost, minimum input for a buck" → Backwards. At 5 V out, a buck's ripple grows from 0.6 A at 8 V to 1.1 A at 16 V. A boost's inductor current is highest at minimum input *(Calculation)*
- **Wrong:** "A common-mode choke can saturate from the DC load current" → The two windings cancel it. Only imbalance and common-mode current magnetize the core. *Common-Mode vs Differential-Mode* has it right *(Reasoning)*
- **Wrong:** ""20 Hz into 8 Ω reflected" needs several henries" → 8 Ω needs 64 mH. A 5 kΩ tube load needs about 40 H *(Calculation)*
- **Wrong:** "Audio output transformers have a low turns count" → Tens of henries takes thousands of primary turns, with a DC resistance of tens to hundreds of ohms *(Reasoning)*
- **Misleading:** "AC resistance matters little in a flyback" → Both windings carry pulses, not smooth DC, so it matters a lot *(Reasoning)*

### 1. What Matters Most

**Before**

> - **Saturation current** — Must exceed the peak inductor current (DC load current + half the ripple current) under worst-case conditions (maximum load, maximum input voltage for boost, minimum input voltage for buck).

**After**

> - **Saturation current** — Must exceed the peak inductor current (DC load current + half the ripple current) under worst-case conditions (maximum load, with minimum input voltage for a boost and maximum input voltage for a buck).

### 2. What Matters Most

**Before**

> - **DC bias handling** — Common-mode chokes carry the full load current as DC. If the core saturates from DC bias, the common-mode impedance drops and filtering is lost. Differential-mode filter inductors also carry DC and must avoid saturation

**After**

> - **DC bias handling** — In a common-mode choke, the load current flows out through one winding and back through the other, so its flux cancels and doesn't saturate the core. Large common-mode currents or an imbalance between the windings can. Differential-mode filter inductors have no such cancellation: they carry the full load current and must be rated for it

### 3. What Matters Less

**Before**

> - DCR (significant only in high-current, low-voltage designs)
>
> - AC resistance (unless operating at very high frequency with significant AC ripple)

**After**

> - DCR on its own (significant only in high-current, low-voltage designs). AC resistance is a different matter: both windings carry current in pulses, not smooth DC, so skin and proximity losses are often larger than the DCR loss

### 4. What Matters Most

**Before**

> For 20 Hz into 8 Ω reflected, the magnetizing inductance needs to be at least several henries

**After**

> A tube stage that wants a 5 kΩ load needs about 40 H just for the reactance to equal the load at 20 Hz (the −3 dB point with a high source impedance), and more for flat bass

### 5. What Matters Less

**Before**

> - DCR (contributes to insertion loss and damping factor, but audio transformers have relatively low turns count)

**After**

> - DCR, within reason (all those henries take thousands of primary turns, so tens to hundreds of ohms is normal. It adds insertion loss and lowers the damping factor)

## Winding and Core Losses

- [ ] Checked · [`content/docs/fundamentals/magnetics-in-practice/winding-and-core-losses.md`](../../content/docs/fundamentals/magnetics-in-practice/winding-and-core-losses.md)

**Why**

- **Wrong:** "Ferrite resistivity is 10⁴–10⁶ Ω·cm" → That is nickel-zinc. Manganese-zinc power ferrite is hundreds to thousands; N87 is 1,000 *([TDK N87](https://www.tdk-electronics.tdk.com/download/528882/71e02c7b9384de1331b3f625ce4b2123/pdf-n87.pdf), [Fair-Rite](https://fair-rite.com/soft-magnetic-ferrites-101/))*
- **Wrong:** "Eddy currents dominate in nickel-zinc ferrite" → Its resistivity is far too high. Other (residual) losses take over *([Fair-Rite](https://fair-rite.com/soft-magnetic-ferrites-101/), resistivity; reasoning)*
- **Misleading:** "Hotter at higher frequency, at constant current, means core loss" → Winding AC resistance rises too, and in a converter the ripple and core flux fall. Same error as on *Diagnosing Magnetics* *(Reasoning)*
- **Imprecise:** "Loss curves are measured at 25 °C" → Power ferrite datasheets lead with 100 °C *([TDK N87](https://www.tdk-electronics.tdk.com/download/528882/71e02c7b9384de1331b3f625ce4b2123/pdf-n87.pdf))*

### 1. Eddy Current Loss

**Before**

> Ferrite cores have very high resistivity (10⁴ to 10⁶ Ω-cm) compared to steel (10⁻⁵ Ω-cm), so eddy current losses are intrinsically low in ferrite. But at MHz frequencies, even ferrite eddy currents matter.

**After**

> Ferrite cores have very high resistivity compared to steel (10⁻⁵ to 10⁻⁴ Ω-cm): hundreds to thousands of Ω-cm for the MnZn ferrites used in power supplies, and 10⁴ Ω-cm to well above 10⁶ Ω-cm for NiZn. Eddy current losses are therefore low in ferrite. But in MnZn at high frequency, they matter again, which is why NiZn takes over there.

### 2. Frequency Dependence in Practice

**Before**

> \| 500 kHz – 5 MHz \| Eddy current \| NiZn ferrite, thin-film materials \|

**After**

> \| 500 kHz – 5 MHz \| Eddy current and residual loss in MnZn; residual loss in NiZn \| High-frequency MnZn grades, NiZn ferrite, thin-film materials \|

### 3. Frequency Dependence in Practice

**Before**

> \| > 5 MHz \| Eddy current, dimensional resonance \| NiZn ferrite, air core \|

**After**

> \| > 5 MHz \| Residual (resonance) loss \| NiZn ferrite, air core \|

### 4. Temperature Effects on Losses

**Before**

> The datasheet loss curves are measured at 25°C and may not reflect operating conditions

**After**

> Datasheets often quote loss at 100°C, near the minimum, so a core running cool can lose more than the headline figure

### 5. In Practice

**Before**

> - Temperature rise that increases with frequency (at constant current) indicates core loss dominance

**After**

> - Temperature rise that increases with frequency points to AC losses, but not to which one: with a fixed ripple current, both core loss and the winding's AC resistance go up. In a converter at fixed voltage, a higher frequency means less ripple and less core flux, so core loss often falls. See [Diagnosing Magnetics]({{< relref "/docs/debugging/diagnosing-magnetics" >}})

## BJTs

- [ ] Checked · [`content/docs/fundamentals/semiconductors/bjts.md`](../../content/docs/fundamentals/semiconductors/bjts.md)

**Why**

- **Wrong:** "V_CE stuck at 0.1–0.3 V: check if the load draws more than the bias allows" → That pulls it **out** of saturation and V_CE rises. Low V_CE means more base drive than the load needs *(Reasoning)*

### 1. In Practice

**Before**

> - A BJT that shows V_CE near 0.1-0.3 V regardless of base current is saturated — check if the load is drawing more current than the bias allows

**After**

> - A BJT that shows V_CE near 0.1-0.3 V regardless of small changes in base current is saturated — there is more base drive than the load current needs. If the load then demands more than β × I_B, the transistor comes out of saturation, and V_CE and heat both rise

## MOSFETs

- [ ] Checked · [`content/docs/fundamentals/semiconductors/mosfets.md`](../../content/docs/fundamentals/semiconductors/mosfets.md)

**Why**

- **Wrong:** "Most modern MOSFETs have protection diodes" → CMOS inputs and some small MOSFETs do. Most discrete power MOSFETs have a bare gate, and the ±20 V limit goes unmentioned *(Reasoning; ESD range in [onsemi AND9059](https://onsemi.com/pub/Collateral/AND9059-D.PDF))*
- **Misleading:** "Choose a gate voltage well above threshold" → Threshold is where it barely conducts. The figure to use is the gate voltage at which on-resistance is specified *([TI CSD17313Q2](https://www.ti.com/lit/ds/symlink/csd17313q2.pdf), specified at 3, 4.5 and 8 V)*
- **Misleading:** "Ringing means high gate impedance; cure it with a gate resistor or a stronger driver" → Those are opposites. Ringing comes from too little resistance, slow edges from too much *(Reasoning)*
- **Misleading:** "As an analog switch, gate low is an open circuit" → The body diode still conducts one way. Blocking both ways takes two back to back *(Reasoning)*
- **Misleading:** "The same device suits switching and linear use" → Modern switching MOSFETs can form hot spots in linear mode well inside their power rating *([Nexperia MOSFET handbook](https://mouser.com/pdfdocs/Nexperia_MOSFET_Handbook.pdf))*

### 1. Threshold Voltage

**Before**

> *(nothing)*

**After**

> - V_th only says where conduction barely starts, often at 250 µA. To know whether a part is fully on at a given gate voltage, look for R_DS(on) specified at that voltage

### 2. Analog vs. Logic-Style Use

**Before**

> The same physical device serves both purposes — the difference is entirely in how it's biased and which region it operates in.

**After**

> In principle the same device serves both purposes — the difference is in how it's biased and which region it operates in. In practice, many modern power MOSFETs are built for switching only. Held in saturation at high voltage, they can form hot spots and fail well inside their power rating. For linear use, check that the datasheet's safe operating area includes a DC line, and stay inside it.

### 3. MOSFET as an Analog Switch

**Before**

> - Gate low = open circuit

**After**

> - Gate low = open circuit in one direction only. The body diode still conducts the other way, so a single discrete MOSFET can't block AC. Use two back to back, or an analog switch IC

### 4. Tips

**Before**

> - For power switching, select MOSFETs by R_DS(on) and ensure V_GS is well above V_th for full enhancement

**After**

> - For power switching, select MOSFETs by R_DS(on) at the gate voltage actually available, not by V_th

### 5. Caveats

**Before**

> Most modern MOSFETs have internal protection diodes, but they have limits

**After**

> So can too much gate drive: the limit is often ±20 V, and lower for logic-level parts. […] CMOS chips and some small MOSFETs have internal protection diodes, but most discrete power MOSFETs have a bare gate

### 6. In Practice

**Before**

> - Switching waveforms that show slow transitions or ringing indicate inadequate gate drive or excessive gate impedance

**After**

> - Slow transitions indicate inadequate gate drive or excessive gate impedance. Ringing indicates the opposite: too little resistance to damp the gate loop's inductance

### 7. In Practice

**Before**

> - A power MOSFET that runs hot in a switching application may not be fully enhanced — verify V_GS is well above V_th

**After**

> - A power MOSFET that runs hot in a switching application may not be fully enhanced — verify that V_GS reaches the voltage at which the datasheet specifies R_DS(on)

### 8. In Practice

**Before**

> - Unexpected oscillation in a MOSFET circuit often traces to Miller capacitance and high gate drive impedance — add a gate resistor or use a lower-impedance driver

**After**

> - Unexpected oscillation in a MOSFET circuit often traces to the gate loop's inductance ringing with the gate capacitance — shorten the loop and add a small gate resistor. False turn-on when the drain rises quickly is the Miller effect, and that one needs a lower-impedance driver

## Balanced vs Unbalanced

- [ ] Checked · [`content/docs/fundamentals/signaling-models/balanced-vs-unbalanced.md`](../../content/docs/fundamentals/signaling-models/balanced-vs-unbalanced.md)

**Why**

- **Wrong:** "An unbalanced source into a balanced input drops CMRR to near zero" → Only if the cold leg is grounded at the receiver. Run to the source's ground, much of the rejection remains *(Reasoning)*
- **Misleading:** "Balanced means equal and opposite voltages" → Balanced means equal impedance to ground. The next page and the glossary say so *(*Single-Ended vs Differential*)*
- **Misleading:** "Audio grounds the shield at one end" → AES48 bonds it to the chassis at both ends. One end is a workaround for equipment wired wrongly inside *([Rane Note 110](https://www.ranecommercial.com/legacy/note110.html), [Rane Note 151](https://ranecommercial.com/legacy/note151.html))*
- **Misleading:** "A transformer balun isolates" → Only with separate windings. Many RF baluns are transmission-line or autotransformer types *(Reasoning)*

### 1. Balanced vs Unbalanced

**Before**

> How those two paths are arranged — one conductor referenced to ground, or two conductors carrying equal and opposite voltages — determines how much noise the link picks up, how far the signal can travel, and what it costs.

**After**

> How those two paths are arranged — one conductor referenced to a shared ground, or two matched conductors — determines how much noise the link picks up, how far the signal can travel, and what it costs.

### 2. Balanced (Differential)

**Before**

> The signal is split across two conductors as equal and opposite voltages. The receiver measures the difference between them, ignoring anything that appears equally on both.

**After**

> Two conductors carry the signal, and both have the **same impedance to ground**. That match is what makes a line balanced. Usually they also carry equal and opposite voltages, as shown here, but the noise rejection comes from the matched impedances, not from the opposite voltages. The receiver measures the difference between the two, ignoring anything that appears equally on both.

### 3. Balanced (Differential)

**Before**

> The source drives two conductors with equal and opposite voltages:

**After**

> The source usually drives the two conductors with equal and opposite voltages:

### 4. Converting Between Them

**Before**

> Provides galvanic isolation.

**After**

> Provides galvanic isolation if the windings are separate. […] Many RF baluns are transmission-line or autotransformer types, which have a DC path through them and don't isolate.

### 5. Tips

**Before**

> - **Ground the shield at one end for audio, both ends for RF.** Audio practice grounds one end to avoid ground loops. RF practice grounds both ends for continuous high-frequency shielding. Using the wrong convention in either domain degrades performance

**After**

> - **Bond a balanced cable's shield to the chassis at both ends.** This is the AES48 method for audio, and RF needs it too. It works when the shield goes to the metal chassis right at the connector, not to signal ground on the board. Much equipment gets that wrong, and then shield current causes hum. Disconnecting the shield at one end is the common workaround, at the cost of weaker protection against radio interference

### 6. Tips

**Before**

> A transformer balun also provides galvanic isolation, which eliminates ground loops entirely

**After**

> A transformer with separate windings also provides galvanic isolation, which breaks the ground loop

### 7. Caveats

**Before**

> - **Driving a balanced input with an unbalanced source loses CMRR.** Connecting a single-ended source to one leg of a differential input and grounding the other leg removes the balance — noise on the ground appears on one input but not the other, and CMRR drops to near zero. A balun or proper differential drive is needed to maintain rejection

**After**

> - **Driving a balanced input with an unbalanced source can lose the CMRR.** It depends on where the other leg is grounded. Grounded at the receiver, the noise between the two grounds appears on one input but not the other, and rejection is lost. Run as a second wire all the way back to the source's ground, the input still rejects much of that noise, limited by the mismatch between the source impedance on one leg and a plain wire on the other. A transformer does better still

## Single-Ended vs Differential

- [ ] Checked · [`content/docs/fundamentals/signaling-models/single-ended-vs-differential.md`](../../content/docs/fundamentals/signaling-models/single-ended-vs-differential.md)

**Why**

- **Wrong:** "A ±200 mV differential signal swings each conductor 200 mV from its middle" → 100 mV. The page's own definition, A minus B, gives that *(Calculation)*
- **Wrong:** "Scope math has poor CMRR because the channels share a ground" → The cause is that the channels and probes are not matched in gain *(Search results for LeCroy and Tektronix; pages would not open. Reasoning)*
- **Wrong:** "Shielding gets worse with frequency because of skin depth" → Skin depth makes a solid shield better. Openings and connections make it worse *(Reasoning)*

### 1. Differential: Both A and B Are Dedicated

**Before**

> - Voltage swings can be smaller — a ±200 mV differential signal has 400 mV of information, while the individual conductors only swing 200 mV from their common-mode level.

**After**

> - Voltage swings can be smaller — a ±200 mV differential signal swings 400 mV peak to peak at the receiver, while each conductor only moves ±100 mV from its common-mode level.

### 2. Why Symmetry Matters More Than Shielding

**Before**

> - Shielding effectiveness degrades with frequency (skin depth, apertures). Good differential balance can maintain high CMRR across a wide bandwidth

**After**

> - Shielding effectiveness often degrades at high frequency, because openings, seams, and the shield's connections start to leak. (The metal itself gets better: skin effect keeps the current on the outside.) Good differential balance can maintain high CMRR across a wide bandwidth

### 3. Tips

**Before**

> - **Use a true differential probe for differential measurements.** Scope math (Ch1 − Ch2) has poor CMRR because both channels share a ground through the scope chassis. A differential probe takes the difference at the tip, before the ground path matters

**After**

> - **Use a true differential probe for differential measurements.** Scope math (Ch1 − Ch2) has poor CMRR because the two channels and probes are never matched exactly in gain, least of all at high frequency. A differential probe takes the difference near the tip, in one matched amplifier

## Measurement Basics

- [ ] Checked · [`content/docs/fundamentals/units-notation-measurement/measurement-basics.md`](../../content/docs/fundamentals/units-notation-measurement/measurement-basics.md)

**Why**

- **Wrong:** "A 4.5-digit meter resolves 10 µV on a 1 V range" → It counts to 19,999, so 1.9999 V: 100 µV *(Calculation)*

### 1. Accuracy, Resolution, and Precision

**Before**

> A 4.5-digit DMM can resolve 10 µV on the 1 V range. But that doesn't mean the reading is accurate to 10 µV

**After**

> A 4.5-digit DMM (19,999 counts) can resolve 100 µV on its 2 V range. But that doesn't mean the reading is accurate to 100 µV

## Notation & Schematics

- [ ] Checked · [`content/docs/fundamentals/units-notation-measurement/notation-schematics.md`](../../content/docs/fundamentals/units-notation-measurement/notation-schematics.md)

**Why**

- **Wrong:** "Chassis: like earth "with a line under". Signal: triangle or "three shorter lines"" → Chassis is a line with slanted strokes, signal a hollow triangle *([IEEE 315 symbols, on Wikipedia](https://en.wikipedia.org/wiki/Ground_(electricity)))*

### 1. Ground Symbols

**Before**

> - **Chassis ground** (similar but with a line under) — Connected to the equipment chassis

**After**

> - **Chassis ground** (one horizontal line with slanted strokes hanging from it) — Connected to the equipment chassis

### 2. Ground Symbols

**Before**

> - **Signal ground** (inverted triangle or single line with three shorter lines) — The circuit's reference point, not necessarily earth

**After**

> - **Signal ground** (hollow triangle pointing down) — The circuit's reference point, not necessarily earth

## Impedance & Reactance

- [ ] Checked · [`content/docs/fundamentals/ac-impedance/impedance-and-reactance.md`](../../content/docs/fundamentals/ac-impedance/impedance-and-reactance.md)

**Why**

- **Misleading:** "A bypass cap that works at 1 kHz is "nearly invisible" at 1 MHz because its impedance fell" → Falling impedance is what makes a bypass cap work better. It reads as the opposite *(Reasoning)*

### 1. Capacitive Reactance

**Before**

> This is why a bypass cap that works great at 1 kHz might be nearly invisible at 1 MHz — its impedance has dropped by three decades.

**After**

> This is why a bypass cap that does little at 1 kHz can be nearly a short to ground at 1 MHz — its impedance has dropped by three decades, which is exactly what a bypass cap is for (until its own inductance takes over).

## Node & Loop Analysis

- [ ] Checked · [`content/docs/fundamentals/circuit-analysis/node-and-loop-analysis.md`](../../content/docs/fundamentals/circuit-analysis/node-and-loop-analysis.md)

**Why**

- **Misleading:** "Exactly 0 V suggests a short to ground; the supply voltage suggests an open to ground" → Each has a second cause: an open on the supply side, or a short to the supply. Resistance with power off tells them apart *(Reasoning)*
- **Imprecise:** "Dependent sources add equations but no unknowns" → Each adds one of both: the controlling variable and the equation for it *(Reasoning)*

### 1. Caveats

**Before**

> These add equations but don't add unknowns. Include their controlling variable in the equations

**After**

> Each one adds an unknown (its controlling variable) and one equation tying that variable to the node voltages or mesh currents, so the system stays solvable

### 2. In Practice

**Before**

> - A node voltage of exactly 0 V where a non-zero value is expected suggests a short to ground

**After**

> - A node voltage of exactly 0 V where a non-zero value is expected suggests a short to ground, or an open circuit between the node and the supply

### 3. In Practice

**Before**

> - A node voltage equal to the supply where it shouldn't be suggests an open circuit in the path to ground

**After**

> - A node voltage equal to the supply where it shouldn't be suggests an open circuit in the path to ground, or a short to the supply. In both cases, a resistance check with the power off tells the two causes apart

## Power Basics

- [ ] Checked · [`content/docs/fundamentals/laws-first-principles/power-basics.md`](../../content/docs/fundamentals/laws-first-principles/power-basics.md)

**Why**

- **Misleading:** "S² = P² + Q²" → Only for sine waves. With rectifiers and switching supplies, harmonics add a third term. The loads page raises this case *(Reasoning)*
- **Imprecise:** "Real power is what is dissipated as heat" → It also does mechanical work, and becomes light or sound *(Reasoning)*

### 1. AC Power: Real, Reactive, and Apparent

**Before**

> - **Real power (P, watts)** — The power actually dissipated as heat. This is what the utility bills for and what heats things up

**After**

> - **Real power (P, watts)** — The power actually delivered, on average: turned into heat, mechanical work, light, or sound. This is what the utility bills for

### 2. AC Power: Real, Reactive, and Apparent

**Before**

> S² = P² + Q²

**After**

> For sine waves, S² = P² + Q². Rectifiers and switching supplies draw current in pulses, and those harmonics add a third term, so S comes out larger than P and Q alone suggest

## Sourcing & Sinking

- [ ] Checked · [`content/docs/fundamentals/laws-first-principles/sourcing-and-sinking.md`](../../content/docs/fundamentals/laws-first-principles/sourcing-and-sinking.md)

**Why**

- **Misleading:** "A sagging HIGH means the source limit has been reached" → It sags in proportion to current from the first milliamp. The limit is where the level leaves its guaranteed range *(Reasoning)*
- **Misleading:** "Connects an LED from a pin to ground, and from supply to pin" → No series resistor is mentioned anywhere on the page *(Reasoning)*

### 1. The Two Sides of Every Current Path

**Before**

> *(nothing)*

**After**

> Either way, the LED needs a series resistor to set the current. Without one, the LED and the pin's own resistance set it, usually above the pin's rating.

### 2. In Practice

**Before**

> **An output HIGH voltage that sags below the expected level under load** indicates the source current limit has been reached. The voltage drop is visible on a multimeter or oscilloscope as a HIGH level that falls short of the rail voltage, proportional to the excess current demand.

**After**

> **An output HIGH voltage that sags below the expected level under load** indicates that the pin is sourcing more current than it can at that level. The output acts like a resistor in series with the rail, so the drop grows with every milliamp. The datasheet limit is where the level stops being guaranteed (V_OH at a given I_OH), not a point where the output suddenly gives way.

### 3. In Practice

**Before**

> **An output LOW voltage that rises above the expected level** indicates the sink current limit has been reached.

**After**

> **An output LOW voltage that rises above the expected level** indicates the same thing on the sinking side: too much current through the output's own resistance.

## SI Units & Prefixes

- [ ] Checked · [`content/docs/fundamentals/units-notation-measurement/si-units-prefixes.md`](../../content/docs/fundamentals/units-notation-measurement/si-units-prefixes.md)

**Why**

- **Misleading:** "Some schematics use "M" for milli" → The live trap is SPICE, where 1M is one **milli**ohm and mega is "Meg". On old capacitors "MF" means microfarad *([ngspice manual](https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml))*

### 1. Milli vs. Micro

**Before**

> Some older schematics use "M" for both mega and milli depending on context. This is terrible practice but does occur. A "100M" resistor could mean 100 MΩ or 100 mΩ — context is everything.

**After**

> Two places where "M" doesn't mean mega:
>
> - **SPICE** ignores capitalization, so `M` means milli. A resistor entered as `1M` is 1 mΩ, not 1 MΩ. Write `1Meg`
>
> - **Old capacitors and schematics** use "MF" or "MFD" for microfarad, and "MMF" for picofarad

## Series & Parallel Analysis

- [ ] Checked · [`content/docs/fundamentals/circuit-analysis/series-and-parallel.md`](../../content/docs/fundamentals/circuit-analysis/series-and-parallel.md)

**Why**

- **Imprecise:** "T and pi networks cannot be reduced by series/parallel" → With a source and a load attached, both can. Bridges and bridged-T networks cannot *(Reasoning)*

### 1. Mixed Series-Parallel Networks

**Before**

> Some networks (bridges, T-networks, pi-networks) can't be fully reduced by series/parallel alone.

**After**

> Some networks (bridges, bridged-T networks, or a T or pi seen as a three-terminal block) can't be fully reduced by series/parallel alone.

## Reed Switches

- [ ] Checked · [`content/docs/fundamentals/electromechanical-devices/reed-switches.md`](../../content/docs/fundamentals/electromechanical-devices/reed-switches.md)

**Why**

- **Imprecise:** "Heads the magnetized-reed problem "Demagnetization"" → The opposite: residual magnetism *(The page itself)*

### 1. Caveats

**Before**

> - Demagnetization — The ferromagnetic reeds can become permanently magnetized over time, especially with high-current switching.

**After**

> - Residual magnetism — The ferromagnetic reeds can become permanently magnetized over time, especially with high-current switching.

## Conservation of Energy

- [ ] Checked · [`content/docs/fundamentals/laws-first-principles/conservation-of-energy.md`](../../content/docs/fundamentals/laws-first-principles/conservation-of-energy.md)

**Why**

- **Imprecise:** "Power balance is KVL applied to the whole circuit" → It takes KCL as well *(Reasoning)*

### 1. Power In = Power Out

**Before**

> This is just the energy form of KVL applied to the whole circuit.

**After**

> It follows from KVL and KCL together, applied to the whole circuit.

## Kirchhoff's Laws

- [ ] Checked · [`content/docs/fundamentals/laws-first-principles/kirchhoffs-laws.md`](../../content/docs/fundamentals/laws-first-principles/kirchhoffs-laws.md)

**Why**

- **Imprecise:** ""Positive term going toward zero"" → Has no clear meaning, right where the sign rule is given *(Reasoning)*

### 1. Using KVL

**Before**

> Entering the + terminal of an element means a voltage drop (positive term going toward zero). Entering the − terminal means a rise.

**After**

> Entering the + terminal of an element means a voltage drop (counted as negative). Entering the − terminal means a rise (counted as positive).

## Leakage, Stray Capacitance & Ringing

- [ ] Checked · [`content/docs/fundamentals/magnetics-in-practice/leakage-and-ringing.md`](../../content/docs/fundamentals/magnetics-in-practice/leakage-and-ringing.md)

**Why**

- **Imprecise:** "k = 0.99 on 1 mH gives 10 µH of leakage" → Per winding. Measured with the secondary shorted, which is what the switch sees, it is about 20 µH *(Calculation)*
- **Imprecise:** "Leakage inductance varies with DC bias" → It is mostly in air, so bias barely changes it *(Reasoning)*

### 1. What It Is

**Before**

> *(nothing)*

**After**

> The secondary's own leakage adds to it, so measuring the primary with the secondary shorted gives about 20 µH, and that total is what the switch sees.

### 2. Caveats

**Before**

> - Leakage inductance is not a fixed number — It varies with frequency (due to skin and proximity effects changing the current distribution), with DC bias (changing the core's permeability), and with assembly variation (winding tension, layer alignment).

**After**

> - Leakage inductance is not a fixed number — It varies with frequency (due to skin and proximity effects changing the current distribution) and with assembly variation (winding tension, layer alignment).
