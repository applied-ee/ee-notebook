# Before and After: Architecture & Abstraction

48 changes on 21 pages, taken from git (`2b37752` to `e7e129d`). Pages with an unsafe finding come first. Only the sentences that changed are shown; […] marks text left out. Tick a page once you have checked it.

**Why** lists the findings logged for the page in [model-review.md](../model-review.md), all sessions included.

## Sequencing, Bring-Up, and Reset Domains

- [ ] Checked · [`content/docs/architecture-abstraction/device-level-thinking/sequencing-bring-up-and-reset-domains.md`](../../content/docs/architecture-abstraction/device-level-thinking/sequencing-bring-up-and-reset-domains.md)

**Why**

- **Unsafe:** "A floating output can make a downstream device operate erratically" → If it drives a motor, heater, or relay, this can start it at power-up. The page gives no remedy: a pull resistor that holds the safe state *(Reasoning)*
- **Wrong:** "A reset does not clear charge trapped in ESD protection structures" → ESD structures do not store state like that. What a reset cannot clear is latch-up *([Wikipedia, Latch-up](https://en.wikipedia.org/wiki/Latch-up))*
- **Misleading:** "Rails must come up core first, then I/O" → It depends on the part. Some need the opposite order and many accept any. The datasheet decides *(Reasoning)*
- **Misleading:** "Bring the analog supply up before the digital one" → Can break a rating. The STM32F103 allows at most 300 mV between VDD and VDDA, during power-up too *([ST DS5319, STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf))*
- **Misleading:** "Handle an unexpected early interrupt by ignoring it" → An interrupt whose source is not cleared fires again at once and locks up the processor. Clear it or mask it *(Reasoning)*

### 1. Power Sequencing

**Before**

> Most devices with multiple supply rails require those rails to come up in a specific order. The sequencing requirements originate from the ICs' internal structure:

**After**

> Many devices with multiple supply rails need those rails to come up in a specific order, while others accept any order. The requirements originate from the ICs' internal structure, so the datasheet of each part decides. These patterns are common, but none is universal:

### 2. Power Sequencing

**Before**

> *(nothing)*

**After**

> Some parts specify the opposite order.

### 3. Power Sequencing

**Before**

> **Analog before digital.** In mixed-signal devices, the analog supply often needs to be stable before the digital supply activates.

**After**

> **Analog before digital.** In some mixed-signal designs with separate converters, the analog supply should be stable before the digital supply activates. Check the limits first: a microcontroller with an analog supply pin often needs both together. The [STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf) allows no more than 300 mV between VDD and VDDA, including during power-up.

### 4. Timing Windows and Vulnerabilities

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **A floating control pin can start a motor, heater, or relay before any firmware runs.** Fit a pull-up or pull-down resistor on every gate, enable, and driver input so that its off state doesn't depend on the processor. The same resistor covers resets, crashes, and firmware updates. Where a false start could hurt someone, that is not enough: add a separate hardware interlock.

### 5. Tips

**Before**

> If an interrupt fires before its handler is fully configured, the system should handle it gracefully (typically by ignoring it) rather than crashing.

**After**

> If an interrupt fires before its handler is fully configured, the system should handle it gracefully (clear or mask its source, because an uncleared interrupt fires again at once) rather than crashing.

### 6. Caveats

**Before**

> - **Reset doesn't restore all state** — A reset typically initializes digital registers to their default values, but it doesn't discharge capacitors, doesn't reset analog bias points instantly, and doesn't clear the charge trapped in ESD protection structures.

**After**

> - **Reset doesn't restore all state** — A reset typically initializes digital registers to their default values, but it doesn't discharge capacitors, doesn't reset analog bias points instantly, and doesn't release a latched-up parasitic thyristor.

## Observability Limits at System Scale

- [ ] Checked · [`content/docs/architecture-abstraction/system-level-thinking/observability-limits.md`](../../content/docs/architecture-abstraction/system-level-thinking/observability-limits.md)

**Why**

- **Unsafe:** "Connecting an instrument creates a ground loop that corrupts the measurement" → It can also cause a short or a shock: an earthed scope clip on a mains-referenced or floating point carries fault current. Opening a mains-powered enclosure needs its own precautions *(Settled on *Isolation Transformer*)*
- **Misleading:** "Clamp a current probe on the main power cable" → Around the whole cable it reads zero, because the two currents cancel. It must go around one conductor *([Wikipedia, Current clamp](https://en.wikipedia.org/wiki/Current_clamp))*

### 1. Measurement Interference

**Before**

> *(nothing)*

**After**

> > **Warning**
>
> > **It can also be dangerous.** An oscilloscope's ground clip is connected to earth. Clipping it to a mains-referenced point, or to a ground at a very different potential, is a short circuit. Measure the voltage between the two grounds first, and use a differential probe where they differ. Before opening a mains-powered enclosure, disconnect it and discharge its capacitors. See [Can I Probe This Safely?]({{< relref "/docs/measurement/safety-high-energy/can-i-probe-safely" >}}).

### 2. Inference from External Observables

**Before**

> Current measurement at the system level is non-invasive (using a current probe on the input cable) and provides a continuous monitor of overall system activity.

**After**

> Current measurement at the system level is non-invasive (using a current probe around one conductor of the input cable) and provides a continuous monitor of overall system activity.

### 3. Tips

**Before**

> *(nothing)*

**After**

> The probe must go around a single conductor: around the whole cable, the outgoing and return currents cancel and it reads about zero. For mains, use a ready-made line splitter rather than stripping the cable.

## Downward Failure Propagation

- [ ] Checked · [`content/docs/architecture-abstraction/abstraction-leakage/downward-failure-propagation.md`](../../content/docs/architecture-abstraction/abstraction-leakage/downward-failure-propagation.md)

**Why**

- **Wrong:** "Over-clocking a peripheral can cause latch-up" → Over-clocking causes errors and heat. Latch-up needs a voltage beyond the rails, or injected current *([Wikipedia, Latch-up](https://en.wikipedia.org/wiki/Latch-up))*
- **Wrong:** "After a brief power cut, parasitic thyristors re-trigger more easily" → They keep no state once the supply is really off. The risks are a supply that never fell far enough to release the latch, and hidden damage from the overcurrent *([Wikipedia, Latch-up](https://en.wikipedia.org/wiki/Latch-up); reasoning)*

### 1. Configuration Errors

**Before**

> The immediate consequence is data corruption, but the secondary consequence is increased switching current, increased power dissipation, and potential latch-up of CMOS structures. The clock frequency is a device-level parameter; the latch-up is a primitive-level failure.

**After**

> The immediate consequence is data corruption, but the secondary consequence is increased switching current, increased power dissipation, and a hotter die that ages faster. The clock frequency is a device-level parameter; the accelerated wear is a primitive-level failure.

### 2. Fault Handling Failures

**Before**

> A latch-up event that's resolved by briefly removing power but not fully resetting all internal state may leave internal parasitic thyristors in a condition where they re-trigger more easily.

**After**

> A latch-up event only clears when the supply falls far enough for the parasitic thyristor to turn off. A brief power cut may not get there, because capacitors or current through the I/O pins hold the rail up. Even after a full power cycle, the overcurrent may have left hidden damage.

## Misdiagnosis from Reasoning at the Wrong Layer

- [ ] Checked · [`content/docs/architecture-abstraction/abstraction-leakage/misdiagnosis-wrong-layer.md`](../../content/docs/architecture-abstraction/abstraction-leakage/misdiagnosis-wrong-layer.md)

**Why**

- **Wrong:** "More capacitance always reduces noise somewhat" → It can add an anti-resonance or make a regulator unstable, which is the point of the example that opens this page *(Reasoning)*

### 1. How to Recognize Wrong-Layer Diagnosis

**Before**

> A wrong-layer fix may coincidentally improve conditions (more capacitance always reduces noise somewhat) without addressing the cause.

**After**

> A wrong-layer fix may coincidentally improve conditions (more capacitance often reduces noise somewhat, though it can also add a resonance or destabilize a regulator) without addressing the cause.

## Upward Failure Propagation

- [ ] Checked · [`content/docs/architecture-abstraction/abstraction-leakage/upward-failure-propagation.md`](../../content/docs/architecture-abstraction/abstraction-leakage/upward-failure-propagation.md)

**Why**

- **Wrong:** "A drifted reference is compensated by the regulator loop" → The loop makes the output follow the reference, so the error passes straight through. It corrects errors in the pass element, not in the reference or the feedback divider *(Calculated)*
- **Misleading:** "2% resistor drift becomes 0.5% error, attenuated by loop gain" → True only for a part inside the forward path. In the feedback divider, 2% can give up to 2% at the output *(Calculated)*

### 1. Why Upward Propagation Makes Diagnosis Hard

**Before**

> A 2% resistor drift might produce a 0.5% voltage error in one configuration (attenuated by loop gain) or a 100% functional failure in another (if the drift pushes an operating point across a threshold).

**After**

> A 2% resistor drift might produce almost no output error in one place (a bias resistor inside a feedback loop, where loop gain corrects it), up to a 2% error in another (the feedback divider, which the loop cannot correct), or a 100% functional failure in another (if the drift pushes an operating point across a threshold).

### 2. Structural Patterns of Upward Propagation

**Before**

> A drifted reference inside a voltage regulator is compensated by the loop — the output stays correct until the loop gain is insufficient to absorb the drift, at which point the output error suddenly becomes large. The loop masks the failure at first and then amplifies it.

**After**

> A weakening pass transistor inside a voltage regulator is compensated by the loop — the output stays correct until the loop runs out of range, at which point the output error suddenly becomes large. The loop masks the failure at first and then lets it through all at once. This does not cover the parts that tell the loop what "correct" is: if the reference or the feedback divider drifts, the loop faithfully regulates to the wrong voltage.

## Interfaces Between Layers

- [ ] Checked · [`content/docs/architecture-abstraction/composition-patterns/interfaces-between-layers.md`](../../content/docs/architecture-abstraction/composition-patterns/interfaces-between-layers.md)

**Why**

- **Wrong:** "A clock arrives before the data it accompanies" → The other way round: data must be stable before the clock edge that captures it *(Reasoning; matches setup time on the same page)*
- **Misleading:** "Reflections occur when driver output and receiver input impedances do not match the line" → Matching at one end is enough. Most receivers are high impedance on purpose *(Reasoning)*

### 1. Signal

**Before**

> - *Impedance mismatch.* The driver's output impedance and the receiver's input impedance don't match the interconnect's characteristic impedance, causing reflections that distort the signal.

**After**

> - *Impedance mismatch.* Neither end of the interconnect is matched to its characteristic impedance, so reflections bounce back and forth and distort the signal. Matching one end, at the source or at the receiver, is usually enough.

### 2. Time

**Before**

> A clock arrives before the data it accompanies.

**After**

> Data is stable before the clock edge that captures it.

## Cross-Subsystem Interactions

- [ ] Checked · [`content/docs/architecture-abstraction/device-level-thinking/cross-subsystem-interactions.md`](../../content/docs/architecture-abstraction/device-level-thinking/cross-subsystem-interactions.md)

**Why**

- **Wrong:** "Crystal oscillators drift 1–10 ppm/°C" → At that rate, 85 °C gives 85–850 ppm. Common crystals stay within tens of ppm over their whole range, and the curve is not linear *(Calculated; [Wikipedia, Crystal oscillator](https://en.wikipedia.org/wiki/Crystal_oscillator))*
- **Misleading:** "Separate ground regions with a single-point connection minimize ground coupling" → Contradicts the caveat on the same page. A solid plane with separated placement is the better default *(Matches *Grounding Strategy in Schematics*)*
- **Misleading:** "With local decoupling the shared rail carries only DC" → Local capacitors supply only the fast part. Slower load steps still come down the shared rail *(Reasoning)*

### 1. Thermal Coupling

**Before**

> - An oscillator's frequency shifts with temperature, typically at 1–10 ppm/°C for crystal oscillators and much more for less stable sources.

**After**

> - An oscillator's frequency shifts with temperature, typically by tens of ppm in total over the full temperature range for crystal oscillators (the curve is not a straight line) and much more for less stable sources.

### 2. Tips

**Before**

> Separate ground regions with a single-point connection minimize ground coupling.

**After**

> A solid ground plane, with noisy and sensitive circuits placed so that their return currents don't overlap, minimizes ground coupling (see [Grounding Strategy in Schematics]({{< relref "/docs/design-development/schematic-design/grounding-strategy-in-schematics" >}})).

### 3. Tips

**Before**

> Each subsystem draws its transient current from its local capacitor rather than from the shared rail. The shared rail carries only the DC current, which doesn't create transient coupling.

**After**

> Each subsystem draws its fast transient current from its local capacitor rather than from the shared rail. Slower load steps still come down the shared rail, so a very sensitive subsystem may also need a filter or its own regulator.

## \"Works Alone\" vs \"Works Integrated\"

- [ ] Checked · [`content/docs/architecture-abstraction/device-level-thinking/works-alone-vs-works-integrated.md`](../../content/docs/architecture-abstraction/device-level-thinking/works-alone-vs-works-integrated.md)

**Why**

- **Wrong:** "A lab supply has near-zero impedance over a wide frequency range and does not droop" → Its leads alone, at about 1 µH, are 0.6 Ω at 100 kHz and 6 Ω at 1 MHz. A regulator on the board with local capacitors is usually better at high frequency. The bench advantage is the lack of other loads *(Calculated)*
- **Imprecise:** "Cable impedance changes with frequency and termination" → The impedance seen *at the input* does. The characteristic impedance is nearly constant *(Reasoning)*

### 1. "Works Alone" vs "Works Integrated"

**Before**

> The power supply is clean — a lab supply with milliohm output impedance.

**After**

> The power supply is clean — a lab supply with nothing else connected to it.

### 2. The Supply Is No Longer Ideal

**Before**

> A lab power supply presents near-zero source impedance across a wide frequency range. It doesn't droop under transient loads, doesn't carry noise from other loads, and doesn't have ground bounce. The device's on-board supply is none of these things:

**After**

> A lab power supply holds its voltage well at low frequency, and it carries no noise from other loads because there are none. It isn't ideal at high frequency: about 1 µH of lead inductance is already 0.6 Ω at 100 kHz, so the board's own capacitors do the work there. The device's on-board supply has its own limits, and it is shared:

### 3. The Load Is No Longer Predictable

**Before**

> - Cable impedance changes with frequency and termination.

**After**

> - The impedance seen looking into a cable changes with frequency, length, and termination.

## What Can and Can't Be Treated as a Black Box

- [ ] Checked · [`content/docs/architecture-abstraction/ics-as-layer-spanning/black-box-boundaries.md`](../../content/docs/architecture-abstraction/ics-as-layer-spanning/black-box-boundaries.md)

**Why**

- **Wrong:** "An op-amp works as specified while its common-mode input is within the supply rails" → Many need headroom. The TL072 input must stay at least 1.5 V above the negative rail *([TI TL072 datasheet](https://www.ti.com/lit/ds/symlink/tl072.pdf))*
- **Misleading:** "Operating at absolute maximum guarantees no permanent damage" → Long exposure at the limit can still harm reliability, and most datasheets say so *(Reasoning)*

### 1. When Black-Box Thinking Works

**Before**

> **The input signals are within specified ranges.** An ADC whose input voltage stays between its reference rails, an op-amp whose common-mode input stays within the supply rails, a logic gate whose input signals meet the threshold specifications — these are all operating within their contracts.

**After**

> **The input signals are within specified ranges.** An ADC whose input voltage stays between its reference rails, an op-amp whose common-mode input stays within its specified range (often narrower than the supply rails: a [TL072](https://www.ti.com/lit/ds/symlink/tl072.pdf) needs its inputs at least 1.5 V above the negative rail), a logic gate whose input signals meet the threshold specifications — these are all operating within their contracts.

### 2. Tips

**Before**

> Operating at or near absolute maximum ratings doesn't guarantee correct behavior; it only guarantees the IC won't be permanently destroyed.

**After**

> Operating at or near absolute maximum ratings doesn't guarantee correct behavior. It doesn't guarantee survival over time either: long exposure at the limits can reduce reliability, and going beyond them can destroy the IC.

## ICs Are Not an Abstraction Level

- [ ] Checked · [`content/docs/architecture-abstraction/ics-as-layer-spanning/ics-are-not-an-abstraction-level.md`](../../content/docs/architecture-abstraction/ics-as-layer-spanning/ics-are-not-an-abstraction-level.md)

**Why**

- **Wrong:** "A single MOSFET in SOT-23 is an IC in the manufacturing sense" → It is a discrete semiconductor. An IC has several interconnected elements on the die *(Reasoning)*

### 1. ICs Are Not an Abstraction Level

**Before**

> It means the circuitry is fabricated on a single semiconductor die and housed in a package. […] A single-transistor MOSFET in a SOT-23 package is an IC in the manufacturing sense, but it's a primitive in the functional sense. An LM7805 voltage regulator is an IC that functions as a subsystem.

**After**

> It means several interconnected circuit elements are fabricated on a single semiconductor die and housed in a package. […] A matched transistor pair on one die is an IC in the manufacturing sense, but it's close to a primitive in the functional sense. (A single MOSFET in a SOT-23 package looks just like an IC, but it is a discrete part.) An LM7805 voltage regulator is an IC that functions as a subsystem.

### 2. Why This Distinction Matters

**Before**

> **A primitive-level IC gets treated like any other component.** A single MOSFET, a discrete diode in a package, or a single resistor network — these are reasoned about in terms of their electrical characteristics.

**After**

> **A primitive-level part gets treated like any other component, whatever its package looks like.** A single MOSFET, a transistor array, or a resistor network — these are reasoned about in terms of their electrical characteristics.

## Designing for Debuggability

- [ ] Checked · [`content/docs/architecture-abstraction/practical-mental-models/designing-for-debuggability.md`](../../content/docs/architecture-abstraction/practical-mental-models/designing-for-debuggability.md)

**Why**

- **Wrong:** "Zero-ohm resistors and solder jumpers disconnect a circuit without soldering" → Both need a soldering iron. What they avoid is cutting traces *(Reasoning)*
- **Misleading:** "Separate analog and digital ground regions joined at one point" → Splitting the plane to make it measurable often causes the noise. Put ground test points on a solid plane instead *(Matches *Grounding Strategy in Schematics*)*
- **Misleading:** "Test points on the bottom side are functionally useless" → Production test fixtures normally probe the bottom. It depends on who needs them *(Reasoning)*
- **Misleading:** "Inner-layer signals can only be probed destructively" → A through via brings them to the surface, unless it is covered with solder mask. Blind and buried vias are the real problem *(Reasoning)*

### 1. Test Points

**Before**

> Test points on the bottom side, under other boards, or behind connectors are functionally useless.

**After**

> Test points under other boards or behind connectors are functionally useless. Bottom-side test points are hard to reach once the board is mounted, but production test fixtures usually probe from that side, so a board that will be built in volume may need both.

### 2. Isolation Points

**Before**

> The ability to disconnect one part of the circuit from another without soldering is invaluable during debugging.

**After**

> The ability to disconnect one part of the circuit from another without cutting traces is invaluable during debugging.

### 3. Ground Test Points

**Before**

> ### Ground Isolation

**After**

> ### Ground Test Points

### 4. Ground Test Points

**Before**

> Separate ground regions for analog and digital circuits, connected at a defined single point, allow ground coupling to be diagnosed. If the analog ground and digital ground have separate test points, the voltage difference between them can be measured — directly revealing ground shift that would otherwise appear as mysterious noise on the analog signals.

**After**

> Ground test points in both the analog and the digital area allow ground coupling to be diagnosed. The voltage difference between them can be measured — directly revealing ground shift that would otherwise appear as mysterious noise on the analog signals. This doesn't require splitting the plane. On most boards a solid plane is quieter, because a split forces return currents to detour (see [Grounding Strategy in Schematics]({{< relref "/docs/design-development/schematic-design/grounding-strategy-in-schematics" >}})).

### 5. Design Decisions That Hurt Debuggability

**Before**

> **Routing critical signals on inner layers only.** A signal that's entirely on inner PCB layers can't be probed without destructive access (via probing or drilling).

**After**

> **Routing critical signals on inner layers only.** A signal that stays on inner PCB layers can only be probed at its vias, and not even there if the vias are blind, buried, or covered with solder mask.

## Environmental and Human Inputs

- [ ] Checked · [`content/docs/architecture-abstraction/system-level-thinking/environmental-and-human-inputs.md`](../../content/docs/architecture-abstraction/system-level-thinking/environmental-and-human-inputs.md)

**Why**

- **Wrong:** "Load dump happens when a large inductive load is disconnected" → It is the battery being disconnected while the alternator charges it. The surge can reach about 120 V *([Wikipedia, Load dump](https://en.wikipedia.org/wiki/Load_dump); matches *Automotive Power Domain*)*
- **Misleading:** "Conformal coating reduces cooling and may cause overheating" → A thin coating hardly matters. Potting and sealed enclosures are what change the cooling *(Reasoning)*
- **Imprecise:** ""Dielectric absorption" used for moisture in the board material" → That term means a capacitor recovering charge after discharge. The effect described is moisture absorption *(Matches the glossary)*

### 1. Power Quality

**Before**

> load dump transients (up to 60 V or higher when a large inductive load is disconnected), cranking voltage sags (down to 4–6 V during engine start), and alternator ripple.

**After**

> load dump transients (roughly 35 V where the vehicle suppresses them, and up to about 120 V where it doesn't, when the battery is disconnected while the alternator is charging it), cranking voltage sags (down to 4–6 V during engine start), and alternator ripple.

### 2. Humidity and Corrosion

**Before**

> **Dielectric absorption and degradation.** Moisture absorbed into PCB substrate materials changes the dielectric constant and loss tangent, affecting high-frequency signal propagation and increasing dielectric losses.

**After**

> **Moisture absorption in the board.** Moisture absorbed into PCB substrate materials changes the dielectric constant and loss tangent, affecting high-frequency signal propagation and increasing dielectric losses.

### 3. Tips

**Before**

> - Conformal coating, potting, and environmental sealing protect against humidity and contamination, but they also affect thermal management. Coating a PCB reduces convective cooling from the board surface.

**After**

> - Conformal coating, potting, and environmental sealing protect against humidity and contamination, but some of them also affect thermal management. A thin conformal coating makes little difference. Potting and sealed enclosures change the cooling a lot, for better or worse.

## Systems as Coordination Problems

- [ ] Checked · [`content/docs/architecture-abstraction/system-level-thinking/systems-as-coordination-problems.md`](../../content/docs/architecture-abstraction/system-level-thinking/systems-as-coordination-problems.md)

**Why**

- **Wrong:** "A 5 V CMOS input threshold of 2.5 V may be close to or above the 3.3 V output level" → 2.5 V is below 3.3 V. The problem is the guaranteed input-high level, about 3.5 V *(Calculated; matches *Logic Families*)*
- **Misleading:** "An intermittent failure usually has a timing race at its root" → Just as often a cracked joint, a connector, or temperature, as *Healthy vs Broken at Each Layer* says *(Reasoning)*

### 1. What Coordination Means

**Before**

> But a 3.3 V CMOS output driving a 5 V CMOS input may fail because the 5 V CMOS threshold (typically 2.5 V) may be close to or above the 3.3 V output level, leaving no noise margin.

**After**

> But a 3.3 V CMOS output driving a 5 V CMOS input may fail because a 5 V CMOS input only guarantees to read a high above about 3.5 V. It may switch at a typical 2.5 V on the bench, but there is no guaranteed noise margin.

### 2. Tips

**Before**

> A consistent failure usually has a consistent mechanism; an intermittent failure usually has a timing race at its root.

**After**

> A consistent failure usually has a consistent mechanism; an intermittent failure often has a timing race at its root. Rule out the physical causes too: cracked joints, worn connectors, and temperature produce the same pattern.

## Why Bench-Stable Designs Fail in Systems

- [ ] Checked · [`content/docs/architecture-abstraction/system-level-thinking/why-bench-stable-designs-fail.md`](../../content/docs/architecture-abstraction/system-level-thinking/why-bench-stable-designs-fail.md)

**Why**

- **Wrong:** "A lab supply has milliohm impedance across a wide frequency range, and the system path makes it 10 to 100 times worse" → Only inside its loop bandwidth. The leads dominate above that, and local capacitors on a board usually do better *(Calculated)*
- **Imprecise:** "CMOS delay increases about 0.3% per °C, so margins shrink when hot" → True of older logic. In low-voltage modern processes delay can grow when *cold*, and hold time is at risk when parts are fast. Test both ends *(Reasoning)*

### 1. Unshared Power

**Before**

> ### Low-Impedance Power

**After**

> ### Unshared Power

### 2. Unshared Power

**Before**

> A lab power supply has output impedance measured in milliohms across a wide frequency range. Its transient response is limited only by its feedback loop bandwidth, typically tens of kilohertz to hundreds of kilohertz. When the circuit under test draws a current transient, the lab supply absorbs it with negligible voltage change.

**After**

> A lab power supply has output impedance measured in milliohms at DC and low frequency, within its feedback loop bandwidth. Above that, its leads dominate: about 1 µH of lead inductance is 0.6 Ω at 100 kHz. The bigger advantage is that nothing else shares it. The only current transients on the supply are the ones the circuit under test creates.

### 3. Unshared Power

**Before**

> The effective source impedance at the point of use — which determines how much the supply voltage changes when the load current changes — may be orders of magnitude higher than the lab supply's impedance. A 10 mΩ lab supply becomes a 100 mΩ or 1 Ω supply after traversing the system's power distribution network.

**After**

> The effective source impedance at the point of use — which determines how much the supply voltage changes when the load current changes — depends on that whole path. At low frequency it can be much higher than the lab supply's: thin traces and connectors turn 10 mΩ into 100 mΩ or more. At high frequency it depends on the local capacitors. And every other load on the same path now moves the voltage too.

### 4. Timing Margin Erosion

**Before**

> In the system, temperature increases propagation delays (for CMOS logic, delay increases roughly 0.3% per °C).

**After**

> In the system, temperature increases propagation delays (for older CMOS logic, delay increases by a few tenths of a percent per °C; in modern low-voltage processes it can increase when *cold* instead). […] Hold margins can fail at the other end, when parts are at their fastest, so both extremes need checking.

## Why Abstractions Exist (and When They Break)

- [ ] Checked · [`content/docs/architecture-abstraction/abstraction-layers/why-abstractions-exist.md`](../../content/docs/architecture-abstraction/abstraction-layers/why-abstractions-exist.md)

**Why**

- **Misleading:** "Abstractions break gradually, not all at once" → Many break abruptly: thermal shutdown, undervoltage lockout, latch-up, or a missed timing edge *(Reasoning)*

### 1. Caveats

**Before**

> - **Abstractions break gradually, not all at once** — A supply doesn't jump from "regulated" to "unregulated." It degrades as conditions approach its limits.

**After**

> - **Abstractions often break gradually** — A supply nearing dropout doesn't jump from "regulated" to "unregulated." It degrades as conditions approach its limits. […] Other breaks are abrupt: thermal shutdown, undervoltage lockout, latch-up, or a missed timing edge gives no such warning.

## From Subsystem to Device

- [ ] Checked · [`content/docs/architecture-abstraction/composition-patterns/from-subsystem-to-device.md`](../../content/docs/architecture-abstraction/composition-patterns/from-subsystem-to-device.md)

**Why**

- **Misleading:** "Split planes listed as a normal ground strategy" → For most mixed-signal boards one solid plane is better *(Matches *Grounding Strategy in Schematics* and *Partitioning*)*

### 1. The Composition Step

**Before**

> Ground strategy — star grounding, split planes, controlled return paths — is a device-level composition concern.

**After**

> Ground strategy — a solid plane with noisy and sensitive circuits kept apart, controlled return paths, star grounding at low frequencies — is a device-level composition concern.

## Collapsed Subsystems

- [ ] Checked · [`content/docs/architecture-abstraction/ics-as-layer-spanning/collapsed-subsystems.md`](../../content/docs/architecture-abstraction/ics-as-layer-spanning/collapsed-subsystems.md)

**Why**

- **Misleading:** "The whole specification of a fixed LDO is determined by the silicon" → Its stability depends on the output capacitor, as the next page explains *(Matches *Why External Components Still Matter*)*

### 1. Levels of Collapse

**Before**

> The entire subsystem specification is determined by the silicon.

**After**

> Almost the entire subsystem specification is determined by the silicon. The exceptions are the external capacitors, which many LDOs need for stability, and the heat path.

## Energy, Information, Time, and Control

- [ ] Checked · [`content/docs/architecture-abstraction/practical-mental-models/energy-information-time-and-control.md`](../../content/docs/architecture-abstraction/practical-mental-models/energy-information-time-and-control.md)

**Why**

- **Misleading:** "Intermittent failures that depend on conditions are almost always timing-related" → Cracked joints, connectors, leakage, and thermal faults are just as common *(Matches *Healthy vs Broken at Each Layer*)*
- **Imprecise:** "A sensor converts physical energy into electrical energy" → Only some do, such as thermocouples and photodiodes. Thermistors and strain gauges change a resistance and need power *(Reasoning)*

### 1. Energy

**Before**

> A sensor converts physical energy (light, pressure, temperature) into electrical energy (voltage or current).

**After**

> Some sensors convert physical energy into electrical energy (a photodiode, a thermocouple); others, such as thermistors and strain gauges, only change a resistance and need power from the circuit.

### 2. Tips

**Before**

> - The time lens is most useful when a circuit "works sometimes" — intermittent failures that depend on conditions are almost always timing-related. Temperature, voltage, and load all affect propagation delays and settling times, creating timing margins that open and close with conditions.

**After**

> - The time lens is most useful when a circuit "works sometimes" — intermittent failures that depend on conditions are often timing-related. (Cracked joints and worn connectors look the same from outside, so check those too.) Temperature, voltage, and load all affect propagation delays and settling times, creating timing margins that open and close with conditions.

## Primitives, Blocks, Subsystems, Devices, Systems

- [ ] Checked · [`content/docs/architecture-abstraction/abstraction-layers/primitives-blocks-subsystems-devices-systems.md`](../../content/docs/architecture-abstraction/abstraction-layers/primitives-blocks-subsystems-devices-systems.md)

**Why**

- **Imprecise:** "Supply sequencing on a multi-rail board given as a system-level question" → A single board is a device by the definition on this page, and *Sequencing, Bring-Up, and Reset Domains* treats sequencing as device-level *(Reasoning)*

### 1. Systems

**Before**

> Is the power supply sequencing correct for this multi-rail board?

**After**

> Do these devices power up in an order that every one of them tolerates?

## How Internal Behavior Leaks Out of ICs

- [ ] Checked · [`content/docs/architecture-abstraction/abstraction-leakage/how-internal-behavior-leaks.md`](../../content/docs/architecture-abstraction/abstraction-leakage/how-internal-behavior-leaks.md)

**Why**

- **Imprecise:** "At low frequency the supply impedance is set by capacitor ESR and plane resistance" → The regulator control loop sets it. Capacitors take over above the loop bandwidth *(Reasoning)*

### 1. Supply Current Modulation

**Before**

> At low frequencies, the supply network's impedance is low (dominated by capacitor ESR and plane resistance), and the voltage variation is small.

**After**

> At low frequencies, the supply network's impedance is low (held down by the regulator's control loop, then by the bulk capacitors above the loop's bandwidth), and the voltage variation is small.

## Healthy vs Broken at Each Layer

- [ ] Checked · [`content/docs/architecture-abstraction/practical-mental-models/healthy-vs-broken-at-each-layer.md`](../../content/docs/architecture-abstraction/practical-mental-models/healthy-vs-broken-at-each-layer.md)

**Why**

- **Imprecise:** "Oscillation needs loop gain above one and 180° of phase shift" → 180° *on top of* the inversion of negative feedback: 360° in total *(Matches the glossary)*

### 1. Broken

**Before**

> A feedback path (intentional or parasitic) creates a loop with gain greater than one and phase shift of 180°, and the block oscillates.

**After**

> A feedback path (intentional or parasitic) creates a loop with a gain of one or more and a total phase shift of 360° (180° of extra lag on top of the inversion in a negative feedback loop), and the block oscillates.
