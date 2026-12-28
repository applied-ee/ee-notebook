# Before and After: Measurement & Test

145 changes on 49 pages, taken from git (`3a0324e` to `889853f`). Pages with an unsafe finding come first. Only the sentences that changed are shown; […] marks text left out. Tick a page once you have checked it.

**Why** lists the findings logged for the page in [model-review.md](../model-review.md), all sessions included.

## Could This Be a Measurement Artifact?

- [ ] Checked · [`content/docs/measurement/calibration-confidence/measurement-artifact.md`](../../content/docs/measurement/calibration-confidence/measurement-artifact.md)

**Why**

- **Unsafe:** "AC on a "dead" circuit is likely a ghost voltage; if LoZ removes it, it was a phantom" → Must be treated as live until proven otherwise. Also on *Digital Multimeter* *(Same rule as *Can I Probe Safely*)*

### 1. Common Artifacts

**Before**

> Test with LoZ mode — ghost voltages collapse to zero, real voltages remain.

**After**

> Test with LoZ mode — ghost voltages collapse to near zero, while a real mains voltage remains. Until that test is done, treat the circuit as live. Afterwards still prove it dead before touching it: check the meter on a known live source, test the circuit, then check the meter again.

### 2. In Practice

**Before**

> - Unexpected AC voltage on "dead" circuit with standard DMM is likely ghost voltage — verify with LoZ

**After**

> - **Unexpected AC voltage on a "dead" circuit** — treat it as live. It may be a ghost voltage, but a backfed or wrongly identified circuit looks the same on a high-impedance meter. Check with LoZ and follow [Can I Probe This Safely?]({{< relref "/docs/measurement/safety-high-energy/can-i-probe-safely" >}})

## What's the ESR / Leakage / Gain?

- [ ] Checked · [`content/docs/measurement/component-testing/esr-leakage-gain.md`](../../content/docs/measurement/component-testing/esr-leakage-gain.md)

**Why**

- **Unsafe:** "Leakage test: apply rated voltage through a meter" → No series resistor for the charging surge, no discharge afterwards. "5 RC" does not describe leakage settling either *(Reasoning)*
- **Wrong:** "ESR falls with lower voltage rating" → The reverse: 1000 µF is 28–30 mΩ at 16 V and 16 mΩ at 50 V *([Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf))*
- **Wrong:** "BC547 gain is 100–300, and above 500 suggests leakage" → 110–800 by grade. A healthy BC547C is 420–800 *([onsemi BC547](https://www.onsemi.com/download/data-sheet/pdf/bc546-d.pdf))*

### 1. ESR: Electrolytic Capacitor Health

**Before**

> \| 1000 µF \| 50V \| 0.05–0.2 Ω \| > 1 Ω \|

**After**

> \| 1000 µF \| 50V \| 0.015–0.08 Ω \| > 0.4 Ω \|

### 2. ESR: Electrolytic Capacitor Health

**Before**

> ESR generally decreases with higher capacitance and lower voltage rating.

**After**

> These are rough figures; low-impedance series can be several times lower. ESR generally decreases with higher capacitance and with a higher voltage rating, because the case is larger. In one low-impedance series (Panasonic FR), 1000 µF is about 28–30 mΩ at 16V and 16 mΩ at 50V.

### 3. Capacitor Leakage Current

**Before**

> **Quantitative check:** Apply rated voltage through a series DMM in µA/mA range. After several minutes (5× RC time constant), current settles to DC leakage current.

**After**

> **Quantitative check:** Apply the rated voltage from a current-limited supply through a series resistor (1 kΩ is common), with the DMM reading current. Start on the mA range: without the resistor, the charging surge can blow the meter's fuse. Wait several minutes for the current to settle. That time comes from the dielectric absorbing charge and the oxide re-forming, not from the RC time constant.
>
> **Warning**
>
> **The capacitor is charged to full voltage when this test ends.** Above about 50V that is a shock hazard, and a large high-voltage capacitor can kill. Discharge it through a power resistor and measure it before touching anything. Bring old electrolytics up slowly, and wear eye protection: a failing one can vent.

### 4. Transistor hFE (Current Gain)

**Before**

> \| Small-signal NPN (2N3904, BC547) \| 100–300 \|

**After**

> \| Small-signal NPN/PNP (2N3904, 2N3906) \| 100–300 \|

### 5. Transistor hFE (Current Gain)

**Before**

> \| Small-signal PNP (2N3906, BC557) \| 100–300 \|

**After**

> \| BC547/BC557 family, by suffix \| A: 110–220, B: 200–450, C: 420–800 \|

## Is There a Ground Loop?

- [ ] Checked · [`content/docs/measurement/noise-interference-grounding/ground-loop.md`](../../content/docs/measurement/noise-interference-grounding/ground-loop.md)

**Why**

- **Unsafe:** "Fix a loop with a mains isolation transformer that "breaks earth ground"" → Most pass earth through, so the loop stays. Defeating that is lifting the safety earth, which the page forbids *(*Isolation Transformer*; reasoning)*
- **Misleading:** "Over 100 mV between grounds: wiring issues" → No upper limit. Volts can mean a missing earth, so stop *(Reasoning)*

### 1. Identifying Ground Loop Hum

**Before**

> \| Smooth sine at 50/60 Hz \| Magnetic coupling — ground loop or transformer leakage \|

**After**

> \| Smooth sine at 50/60 Hz \| Ground loop, transformer leakage field, or electric-field pickup on a high-impedance or unshielded node \|

### 2. Measuring Ground Potential Difference

**Before**

> \| > 100 mV \| Large — different ground references or wiring issues \|

**After**

> \| 100 mV – 1 V \| Large — different ground references or wiring issues \|
>
> \| More than a few volts \| Stop. One device may have lost its safety earth, and its chassis may be live. Unplug both and check the earth connections before joining them with a signal cable \|

### 3. Fixing Ground Loops

**Before**

> \| Isolation transformer \| Breaks earth ground via transformer \| Test setups \|

**After**

> \| Signal isolation transformer \| Breaks the signal cable's ground connection \| Test setups \|

### 4. Tips

**Before**

> *(nothing)*

**After**

> - A mains isolation transformer is not a ground loop fix. Most pass the safety earth straight through, so the loop stays; defeating that is the same as lifting the earth. See [Isolation Transformer]({{< relref "/docs/debugging/tools-and-fixtures/isolation-transformer" >}})

## Bulk Capacitance & Battery Behavior

- [ ] Checked · [`content/docs/measurement/power-rails-supplies/bulk-cap-battery.md`](../../content/docs/measurement/power-rails-supplies/bulk-cap-battery.md)

**Why**

- **Unsafe:** "Holdup test: scope the input before the regulator" → On a mains supply that puts an earthed clip on the line side *(Reasoning)*
- **Misleading:** "10 µF should be below 1 Ω" → *ESR, Leakage & Gain* says 1–5 Ω. Both can be right: it depends on the series *([Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf): 0.34 Ω for a low-impedance part)*

### 1. Bulk Capacitor ESR

**Before**

> **ESR reference values (approximate):**

**After**

> **ESR reference values (approximate, low-impedance series at 100 kHz):**

### 2. Bulk Capacitor ESR

**Before**

> *(nothing)*

**After**

> General-purpose parts can be several times higher and still be healthy.

### 3. Holdup Time Measurement

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **On a mains-powered supply, don't clip an ordinary scope probe to the input side.** The primary is at mains potential and the probe's ground clip is earthed. Use a high-voltage differential probe rated for it, or trigger on the falling output instead.

## Which Probe Type for This Situation?

- [ ] Checked · [`content/docs/measurement/probing-technique/probe-selection.md`](../../content/docs/measurement/probing-technique/probe-selection.md)

**Why**

- **Unsafe:** "1× probe: 300 V" → 150 V on the 1× setting *([Tektronix P2220](https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/P2220_P2221_Datasheet.pdf))*
- **Misleading:** "Differential probes: up to 1 GHz, 600–1500 V common mode" → Not in one probe. A 1 GHz model allows ±35 V *([Tektronix TDP1000](https://xDevs.com/doc/Tektronix/TDP1000/TDP1000-TDP0500-P6251-Probe-Datasheet-51W1999710.pdf))*

### 1. Passive 10x Probe

**Before**

> **Bandwidth:** 100–500 MHz \| **Input:** 10 MΩ ‖ ~12–15 pF \| **Max voltage:** ~300V CAT I

**After**

> **Bandwidth:** 100–500 MHz \| **Input:** 10 MΩ ‖ ~12–15 pF \| **Max voltage:** often ~300V, falling at high frequency — check the probe's rating and category

### 2. Passive 1x Probe

**Before**

> **Bandwidth:** 6–15 MHz \| **Input:** 1 MΩ ‖ ~100+ pF \| **Max voltage:** ~300V CAT I

**After**

> **Bandwidth:** 6–15 MHz \| **Input:** 1 MΩ ‖ ~100+ pF \| **Max voltage:** often lower than the same probe at 10x
>
> **Warning**
>
> **Switching a probe from 10x to 1x can halve its voltage rating.** A Tektronix P2220 is rated 300V CAT II at 10x but 150V CAT II at 1x. The scope input also sees the full voltage instead of a tenth of it.

### 3. Differential Probes

**Before**

> **Bandwidth:** 25 MHz – 1 GHz+ \| **Common-mode:** 600V – 1500V

**After**

> \| Type \| Bandwidth \| Common-mode range \|
>
> \|------\|-----------\|-------------------\|
>
> \| High-voltage \| 25–200 MHz \| 600V – 1500V \|
>
> \| High-speed \| 500 MHz – 1 GHz+ \| Tens of volts or less (±35V on a Tektronix TDP1000) \|
>
> No single probe offers both. Never use a high-speed differential probe on mains or a high-voltage bus.

## Is My Instrument Rated for This?

- [ ] Checked · [`content/docs/measurement/safety-high-energy/instrument-ratings.md`](../../content/docs/measurement/safety-high-energy/instrument-ratings.md)

**Why**

- **Unsafe:** "CAT IV covers the primary side of a distribution transformer" → That is medium voltage, thousands of volts. CAT IV is the low-voltage service *([Fluke multimeter guide](https://www.fluke.com/en-us/learn/blog/safety/multimeter-guide): CAT IV is "where low-voltage connection ... is made to utility power")*
- **Unsafe:** "Swap glass fuses for HRC before mains work" → A fuse swap does not upgrade a meter, and voltage inputs are often unfused *(Same page, Caveats; reasoning)*
- **Unsafe:** "The CAT category matters more than the voltage number." Both must be met. Missed in the pilot, found again on the DMM page

### 1. CAT Ratings

**Before**

> The CAT category matters more than the voltage number for safety.

**After**

> So voltage alone is a poor guide, but it still counts: the meter must meet both the category and the voltage. A CAT III-300V meter is not safe on a 480V panel.

## Is the Signal Present at This Node?

- [ ] Checked · [`content/docs/measurement/signals-waveforms/signal-present.md`](../../content/docs/measurement/signals-waveforms/signal-present.md)

**Why**

- **Unsafe:** "Trace audio with a speaker or headphones and a 1–10 µF capacitor" → No capacitor voltage rating and no limit on the circuit. Valve and mains-connected stages carry hundreds of volts, and the charging thump goes to the ears *(Reasoning)*
- **Wrong:** "True RMS DMMs reach 1 MHz" → Up to 20–100 kHz for handhelds *([Fluke 87V specifications](https://www.farnell.com/datasheets/2830418.pdf))*
- **Misleading:** "Same method works on every stage" → 8 Ω shorts out a preamp stage. It needs an amplifier *(*Signal Tracer*; calculation)*

### 1. Audio Signal Tracing

**Before**

> For tracing audio signals through an audio chain without a scope, connect a small speaker or headphone through a DC-blocking capacitor (~1–10 µF) to avoid DC current through the speaker. Touch the probe to each stage: input jack, preamp output, tone control, power amp input. Listening reveals exactly where in the chain the signal stops, plus qualitative assessment of distortion, hum, and noise — the ear is remarkably good at detecting these.

**After**

> For tracing audio signals through an audio chain without a scope, use a small battery-powered amplifier and speaker, fed through a DC-blocking capacitor (~100 nF) and a series resistor (10–100 kΩ). A bare speaker won't do: 8 Ω shorts out a preamp stage, and 10 µF into 8 Ω passes nothing below about 2 kHz. [Signal Tracer]({{< relref "/docs/debugging/tools-and-fixtures/signal-tracer" >}}) covers building one. Touch the probe to each stage: input jack, preamp output, tone control, power amp input. Listening reveals exactly where in the chain the signal stops, plus qualitative assessment of distortion, hum, and noise — the ear is remarkably good at detecting these.
>
> **Warning**
>
> **The blocking capacitor is all that stands between the circuit and the listener.** Valve stages carry hundreds of volts, and some radios and amplifiers have a chassis connected directly to mains. Use a capacitor rated well above the highest voltage in the equipment, never trace a mains-connected circuit this way, and use a speaker instead of headphones, because the thump on contact can be very loud.

### 2. Caveats

**Before**

> - DMM AC mode has limited bandwidth (typically a few hundred Hz to 100 kHz for average-responding meters, up to ~1 MHz for true RMS).

**After**

> - DMM AC mode has limited bandwidth (often about 1 kHz for basic handhelds, 20–100 kHz for better true RMS models).

## Current Measurement & Probing

- [ ] Checked · [`content/docs/measurement/test-instruments/current-measurement.md`](../../content/docs/measurement/test-instruments/current-measurement.md)

**Why**

- **Unsafe:** "Clamps and probes are safe on existing wiring" → Scope current probes are for insulated wire, and splitting a mains cord exposes conductors *([Tektronix TCP0030 manual](https://valuetronics.com/cdn/shop/files/Tektronix_TCP0030_Instruction_Manual.pdf): "Do not put uninsulated conductors in the probe")*
- **Wrong:** "A short circuit has normal voltage" → It pulls the voltage down *(Ohm's law)*
- **Wrong:** "Burden voltage makes a device run longer than expected" → It hides current, so real life is shorter than predicted *(Reasoning)*
- **Misleading:** "A shunt works at any frequency" → 5 nH in a 10 mΩ shunt takes over above 320 kHz *(Calculation)*
- **Misleading:** "Use the µA range for sleep current" → A 50 mA wake-up burst drops 5 V in a 100 Ω shunt and resets the board *(Calculation)*
- **Misleading:** "A 5 A USB charger giving 3 A is a limit or cable drop" → Usually the cable: above 3 A it must be electronically marked *([TI SSZTBJ8](https://ti.com/lit/pdf/ssztbj8))*
- **Imprecise:** "Burden voltage is 10–200 mV" → Up to 720 mV at 400 mA *([Fluke 87V specifications](https://www.farnell.com/datasheets/2830418.pdf): 1.8 mV/mA)*

### 1. Why Current Measurement Matters

**Before**

> - **Fault detection:** A short circuit has normal voltage but excessive current.

**After**

> - **Fault detection:** A partial short can leave the voltage nearly normal while the current is far too high.

### 2. DMM Current Mode

**Before**

> the meter's shunt drops voltage (10–200 mV typically), which affects the circuit

**After**

> the meter's shunt drops voltage (tens of mV up to several hundred at full scale; a Fluke 87V drops 720 mV at 400 mA), which affects the circuit

### 3. Shunt Resistor + Oscilloscope/DMM

**Before**

> - Works at any frequency (see waveform, not just average)

**After**

> - Shows the waveform, not just the average, up to the frequency where shunt inductance takes over

### 4. Shunt Resistor + Oscilloscope/DMM

**Before**

> - Shunt inductance affects high-frequency measurements

**After**

> - Shunt inductance affects high-frequency measurements, and low values suffer most: 5 nH exceeds a 10 mΩ shunt's resistance above about 320 kHz. Fast edges then show false spikes

### 5. Current Clamp (Clamp Meter)

**Before**

> - Safe for high-current measurements

**After**

> - No connection to the conductor, so it suits high currents, within the clamp's CAT rating

### 6. Current Probe (Oscilloscope)

**Before**

> - Can measure very high currents safely

**After**

> - Can measure very high currents

### 7. Current Probe (Oscilloscope)

**Before**

> *(nothing)*

**After**

> **Warning**
>
> **Scope current probes are meant for insulated wire.** The Tektronix TCP0030 manual says not to put uninsulated conductors in the probe, and that enamel on a winding doesn't count as insulation. For mains equipment, don't slit a power cord to separate the wires. Use a line splitter made for the purpose.

### 8. Tips

**Before**

> *(nothing)*

**After**

> - Watch for wake-ups on the µA range — its shunt is around 100 Ω, so a 50 mA radio burst would drop 5V and reset the board. Short the meter with a switch or jumper while the device starts, or use a low-value shunt with an amplifier

### 9. In Practice

**Before**

> - A device that runs longer on battery than expected may be measuring current with the DMM burden voltage artificially lowering the supply voltage and reducing clock speed or radio power

**After**

> - Battery life that is shorter than the measured current predicts may come from the measurement — the DMM's burden voltage lowers the supply, so the device draws less while it is being measured than in real use

### 10. In Practice

**Before**

> - A "5A" USB charger that only delivers 3A may have a current limit, or the cable drop may be triggering the load's undervoltage protection

**After**

> - A "5A" USB-C charger that only delivers 3A usually has the wrong cable — above 3A, the cable must be electronically marked. Cable drop triggering the load's undervoltage protection is another cause

## Digital Multimeter (DMM)

- [ ] Checked · [`content/docs/measurement/test-instruments/dmm.md`](../../content/docs/measurement/test-instruments/dmm.md)

**Why**

- **Unsafe:** "The CAT category matters more than the voltage" → Both must be met. CAT III-300V is not safe at 480 V. Also on *Instrument Ratings*, missed in the pilot *(Reasoning)*
- **Wrong:** "±28 mV at 5 V is ±0.85% at 3.3 V" → The error at 3.3 V is ±19.5 mV, or 0.6% *(Calculation)*
- **Wrong:** "3.28 V at ±(0.7% + 5) means 3.23 to 3.33 V" → 3.25 to 3.31 V *(Calculation)*

### 1. Key Specs and What They Mean

**Before**

> \| Basic DC accuracy \| Error spec, usually ±(% of reading + counts). Example: ±(0.5% + 3) \| This is the confidence interval on any reading. On a 5.000V reading, ±(0.5% + 3) means ±28 mV. For a 3.3V rail, that is ±0.85% — fine for presence checks, marginal for regulation verification \|

**After**

> \| Basic DC accuracy \| Error spec, usually ±(% of reading + counts). Example: ±(0.5% + 3) \| This is the confidence interval on any reading. On a 5.000V reading, ±(0.5% + 3) means ±28 mV. On a 3.3V rail it is ±19.5 mV, or ±0.6% — fine for presence checks, marginal for regulation verification \|

### 2. Key Specs and What They Mean

**Before**

> \| CAT rating \| Safety category and voltage — indicates the fault current the meter can withstand \| CAT III-600V means safe for distribution-level measurements up to 600V. CAT III-1000V handles more energy. CAT II is only for plug-in appliance circuits. Higher CAT number = higher fault energy tolerance \|

**After**

> \| CAT rating \| Safety category and voltage — indicates the fault current the meter can withstand \| CAT III-600V means safe for distribution-level measurements up to 600V. CAT III-1000V handles more energy. CAT II is only for plug-in appliance circuits. Higher CAT number = higher fault energy tolerance. Both the category and the voltage must be enough for the job \|

### 3. Key Specs and What They Mean

**Before**

> \| LoZ mode \| Low input impedance mode (~3–10 kΩ instead of 10 MΩ) \| Rejects "ghost voltages" caused by capacitive coupling to nearby live conductors. If a reading disappears in LoZ mode, it was a phantom voltage \|

**After**

> \| LoZ mode \| Low input impedance mode (~3–10 kΩ instead of 10 MΩ) \| Rejects "ghost voltages" caused by capacitive coupling to nearby live conductors. A reading that disappears in LoZ mode came from a source too weak to drive a few kΩ: usually a phantom voltage, sometimes a real high-impedance signal. On mains wiring, LoZ alone does not prove a circuit dead \|

### 4. Tips

**Before**

> - Use the MIN/MAX hold function to capture transient events — it records the highest and lowest readings seen since MIN/MAX was activated

**After**

> - Use the MIN/MAX function to capture slow dips and peaks — it records the highest and lowest readings since it was activated. It typically needs about 100 ms, so shorter events need a peak mode or a scope

### 5. Caveats

**Before**

> The CAT category matters more than the voltage number for safety

**After**

> Comparing meters by voltage alone is a mistake, but so is ignoring it: a CAT III-300V meter is not safe on a 480V panel. The meter must meet both the category and the voltage

### 6. In Practice

**Before**

> - A 3.3V rail that reads 3.28V on a mid-range DMM (±0.7% + 5 counts) could actually be anywhere from 3.23V to 3.33V — the reading is consistent with both in-spec and out-of-spec regulation.

**After**

> - A 3.3V rail that reads 3.28V on a mid-range DMM (±0.7% + 5 counts) could actually be anywhere from 3.25V to 3.31V — for a ±1% rail (3.267–3.333V), the reading is consistent with both in-spec and out-of-spec regulation.

## Electronic Load

- [ ] Checked · [`content/docs/measurement/test-instruments/electronic-load.md`](../../content/docs/measurement/test-instruments/electronic-load.md)

**Why**

- **Unsafe:** "Set CV to 3.0 V to discharge a battery to cutoff" → The load pulls the cell straight to 3.0 V: 24 A from a full 50 mΩ cell. Use constant current with a cutoff *(Calculation; [GW Instek](https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/Instek-ElectricVehicleBatteryTest.pdf) starts in CC)*

### 1. What It Does

**Before**

> Less commonly used but valuable for battery testing (discharge to a cutoff voltage) and for testing current-limited sources.

**After**

> Less commonly used but valuable for testing current-limited sources such as chargers and solar panels. It is dangerous on a battery without a current limit.

### 2. Constant Voltage (CV)

**Before**

> - Battery discharge to a cutoff voltage (set CV to 3.0V and let the load run until current drops to zero)

**After**

> *(nothing)*

### 3. Constant Voltage (CV)

**Before**

> *(nothing)*

**After**

> - Simulating a battery when testing a charger
>
> **Warning**
>
> **Don't discharge a battery in plain CV mode.** Set to 3.0V, the load tries to pull a full 4.2V cell down to 3.0V at once. With 50 mΩ of internal resistance that is about 24A, limited only by the cell and the load, and enough to overheat a lithium cell. Use CC mode with a low-voltage cutoff, or a combined CC+CV mode that starts at a set current. If the load has no cutoff, don't leave it unattended.

### 4. Caveats

**Before**

> Use the load's voltage limits and current limits as safety backstops.

**After**

> Use the load's voltage limits and current limits as safety backstops, put a fuse at the battery terminal, and check polarity before connecting.

## ESR Meter

- [ ] Checked · [`content/docs/measurement/test-instruments/esr-meter.md`](../../content/docs/measurement/test-instruments/esr-meter.md)

**Why**

- **Unsafe:** "Discharge with 100 Ω" → At 400 V that is 4 A and 1600 W. A small resistor can burn open and leave the capacitor charged. No check afterwards *(Calculation; *Can I Probe Safely*: 1–10 kΩ, 5–25 W)*
- **Wrong:** "The meter needs enough capacitive reactance" → It needs little. The next sentence says so *(Contradiction on the page)*
- **Imprecise:** "Datasheet ESR is usually at 120 Hz" → Low-impedance series give 100 kHz values *([Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf))*

### 1. Key Specs and What They Mean

**Before**

> \| Capacitance range \| Minimum to maximum capacitance the meter can measure \| The meter needs enough capacitive reactance at the test frequency to separate ESR from total impedance. Small caps (below ~0.3 µF) may have too much reactance at 100 kHz for an accurate ESR reading \|

**After**

> \| Capacitance range \| Minimum to maximum capacitance the meter can measure \| The capacitor's reactance at the test frequency must be small, so that what is left is mostly ESR. Small caps (below ~0.3 µF) may have too much reactance at 100 kHz for an accurate ESR reading \|

### 2. Gotchas and Limits

**Before**

> Always discharge first with a resistor (100Ω works, and avoids the spark and stress of a screwdriver short).

**After**

> Always discharge first with a power resistor of 1–10 kΩ, rated 5–25W, with insulated leads, then measure the voltage to confirm. Never use a screwdriver. A 100Ω resistor is fine only at low voltage: across a 400V capacitor it draws 4A and 1600W, and a small one can burn open and leave the capacitor charged. See [Can I Probe This Safely?]({{< relref "/docs/measurement/safety-high-energy/can-i-probe-safely" >}}).

### 3. Tips

**Before**

> Datasheet ESR specs are specified at rated conditions (usually 120 Hz and 20°C for aluminum electrolytics) — the 100 kHz test frequency ESR is usually lower

**After**

> Low-impedance series list impedance at 100 kHz and 20°C, which compares directly. General-purpose parts often give only a loss figure (tan δ) at 120 Hz, and ESR at 100 kHz is usually lower than that implies

### 4. Caveats

**Before**

> - **Test frequency matters more than you might think** — Datasheet ESR is often specified at 120 Hz; meter tests at 100 kHz.

**After**

> - **Test frequency matters more than you might think** — Some datasheets specify loss at 120 Hz, while the meter tests at 100 kHz.

## Oscilloscope

- [ ] Checked · [`content/docs/measurement/test-instruments/oscilloscope.md`](../../content/docs/measurement/test-instruments/oscilloscope.md)

**Why**

- **Unsafe:** "Use CH1 − CH2 when neither side is ground-referenced" → The page never says the ground clips are earthed, so clipping one to that circuit is a short *(*Isolation or Differential*)*
- **Wrong:** "3% low at 70% of bandwidth" → 15–18% low *(Calculation)*

### 1. Gotchas and Limits

**Before**

> - **Bandwidth is −3 dB, not a cutoff:** A 100 MHz scope seeing a 100 MHz signal reads ~30% low in amplitude. At 70% of bandwidth, the error is still ~3%. For accurate amplitude, keep the signal frequency below 1/3 to 1/5 of the scope bandwidth.

**After**

> **Warning**
>
> **The ground clips are connected to earth and to each other.** Clipping one to any point that isn't at earth potential shorts that point to earth, and on a mains-connected circuit the result can be explosive. Never float the scope by defeating its earth. See [Isolation or Differential]({{< relref "/docs/measurement/safety-high-energy/isolation-differential" >}}).
>
> - **Bandwidth is −3 dB, not a cutoff:** A 100 MHz scope seeing a 100 MHz signal reads ~30% low in amplitude. At 70% of bandwidth, a typical scope still reads 15–18% low. For accurate amplitude, keep the signal frequency below 1/3 to 1/5 of the scope bandwidth.

### 2. Tips

**Before**

> - Use math channels for differential measurements (CH1 − CH2) to see the voltage across a component when neither side is ground-referenced

**After**

> - Use math channels for differential measurements (CH1 − CH2) to see the voltage across a component when neither side is at ground. Put a tip on each side and both clips on circuit ground, never on the component. This works only when circuit ground is safe to earth; otherwise use a differential probe

## Is the Gain Structure Correct Through the Signal Chain?

- [ ] Checked · [`content/docs/measurement/audio-analog/gain-structure.md`](../../content/docs/measurement/audio-analog/gain-structure.md)

**Why**

- **Wrong:** "Most DMMs are accurate to a few hundred kHz" → Handhelds are usually good to about 1 kHz, better ones to 20–100 kHz *([Fluke 87V specifications](https://www.farnell.com/datasheets/2830418.pdf): 20 kHz at best; *Digital Multimeter*)*
- **Imprecise:** "A single-5 V op-amp clips at 0.2 V and 4.5 V" → Depends on the part. An LM358 stops about 1.5 V below the positive rail *([TI LM358](https://www.ti.com/lit/ds/symlink/lm358.pdf))*
- **Imprecise:** "True RMS meters are right on any waveshape" → Only within their bandwidth and crest factor *(*Digital Multimeter*, Caveats)*

### 1. Finding Clipping Points

**Before**

> \| Op-amp (single 5V) \| ~0.2V to ~4.5V \|

**After**

> \| Op-amp (single 5V, rail-to-rail) \| Within tens of mV of each rail at light load \|
>
> \| Op-amp (single 5V, LM358 type) \| Near 0V to ~3.5V \|

### 2. Caveats

**Before**

> - DMM bandwidth limits apply — most are accurate only to a few hundred kHz

**After**

> - DMM bandwidth limits apply — most handhelds are accurate only to about 1 kHz, better ones to 20–100 kHz

### 3. Caveats

**Before**

> - True RMS meters give correct readings on any waveshape; average-responding meters only accurate on sine waves

**After**

> - True RMS meters read correctly on any waveshape within their bandwidth and crest factor; average-responding meters only accurate on sine waves

## Is This Sensor Outputting the Expected Voltage/Current?

- [ ] Checked · [`content/docs/measurement/audio-analog/sensor-output.md`](../../content/docs/measurement/audio-analog/sensor-output.md)

**Why**

- **Wrong:** "Use a 4-wire connection for long bridge cables" → A full bridge already needs four wires. Sensing the excitation makes six *(Reasoning)*
- **Misleading:** "A covered phototransistor reads near 0 V" → Only with the load at the emitter. With a pull-up at the collector it reads high *(Reasoning)*
- **Imprecise:** "Look up the thermocouple voltage, then add the cold-junction temperature" → Convert the cold junction to millivolts, add, then look up. The shortcut is 1.5 °C out for type K at 500 °C *(Calculation with NIST coefficients)*
- **Imprecise:** "Below 4 mA or above 20 mA is a fault" → Loops following NAMUR NE43 use 3.6 to 21 mA *([TI TIDUC03](https://ti.com/lit/pdf/tiduc03))*

### 1. Voltage-Output Sensors

**Before**

> \| Phototransistor \| DC voltage \| Varies with light intensity \| Cover = near 0V; shine light = increased voltage \|

**After**

> \| Phototransistor \| DC voltage \| Varies with light intensity \| Load resistor at the emitter: covered = near 0V, light raises it. Pull-up at the collector: covered = near Vcc, light lowers it \|

### 2. Current-Output Sensors (4–20 mA)

**Before**

> - < 4 mA = sensor fault, wiring open, or power issue
>
> - > 20 mA = sensor fault or wiring error

**After**

> - Slightly outside 4–20 mA = measurement just out of range. Transmitters that follow NAMUR NE43 use 3.6–21 mA
>
> - Below 3.6 mA = sensor fault, open wiring, or power issue
>
> - Above 21 mA = sensor fault or wiring error

### 3. Thermocouple Measurement

**Before**

> With a standard DMM in mV mode, read millivolt output and look up in thermocouple reference table, then add cold junction compensation (the reading is the difference between hot and cold junctions).

**After**

> With a standard DMM in mV mode, read the millivolt output, which is the difference between the hot and cold junctions. Measure the cold-junction temperature, convert it to millivolts with the thermocouple reference table, add that to the reading, and look up the total. Adding temperatures instead of millivolts is a shortcut that drifts as the curve bends: about 1.5°C off for type K at 500°C.

### 4. Caveats

**Before**

> - Lead resistance matters for bridge sensors — use 4-wire connection for long cable runs

**After**

> - Lead resistance matters for bridge sensors — a full bridge already uses four wires (two excitation, two signal). For long runs, add two sense wires so the excitation is measured at the bridge (6-wire)

## When Was This Last Calibrated / Compensated?

- [ ] Checked · [`content/docs/measurement/calibration-confidence/calibration-compensation.md`](../../content/docs/measurement/calibration-confidence/calibration-compensation.md)

**Why**

- **Wrong:** "Self-calibration adjusts timebase accuracy" → It corrects the internal signal path. Nothing inside the scope is a better clock to compare with *([Tektronix TBS1000C manual](https://people.ece.ubc.ca/eng-services/files/manuals/Man_DSO_TEK-TBS1000C.pdf))*

### 1. Scope Self-Cal: Monthly or After Temperature Changes

**Before**

> Self-cal adjusts DC offset, vertical gain accuracy, timebase accuracy, channel-to-channel delay, and ADC linearity.

**After**

> What self-cal adjusts varies by model, but it is mainly DC offset and gain errors in the vertical signal path caused by temperature and drift. It can't correct the timebase, because the scope has no better clock inside to compare against.

## Is My Instrument Accurate Enough for This?

- [ ] Checked · [`content/docs/measurement/calibration-confidence/instrument-accuracy.md`](../../content/docs/measurement/calibration-confidence/instrument-accuracy.md)

**Why**

- **Wrong:** "A 2000-count meter resolves 1 mV on a 4 V range" → It resolves 1 mV on a 2 V range, and reads 5 V as 5.00 *(Arithmetic)*

### 1. DMM Resolution and Accuracy

**Before**

> \| DMM type \| Display counts \| Resolution (on 4V range) \|

**After**

> \| DMM type \| Display counts \| Resolution (on 2V range) \|

### 2. DMM Resolution and Accuracy

**Before**

> ±(0.5% + 3 counts) measuring 5.000V = ±(0.025V + 0.003V) = ±0.028V

**After**

> ±(0.5% + 3 counts) measuring 5.000V on a 6000-count meter (1 mV per count) = ±(0.025V + 0.003V) = ±0.028V

### 3. DMM Resolution and Accuracy

**Before**

> *(nothing)*

**After**

> A 2000-count meter has to use its 20V range for this, where a count is 10 mV, and the same spec gives ±0.055V.

## What's the Actual Uncertainty?

- [ ] Checked · [`content/docs/measurement/calibration-confidence/measurement-uncertainty.md`](../../content/docs/measurement/calibration-confidence/measurement-uncertainty.md)

**Why**

- **Wrong:** "A 3½-digit meter shows 4.000 V, or 3.3021 V" → Needs more than 4000 counts, or more than 33,000 *(Arithmetic)*
- **Wrong:** "A 0.1% gap between scope and counter is timebase accuracy" → That is 1000 ppm, twenty times a 50 ppm timebase *(Calculation)*
- **Misleading:** "Trust scope timing to 0.01%" → On short intervals the sample spacing dominates: 1 ns in 10 ns is 10% *(Calculation)*

### 1. Resolution vs. Accuracy vs. Precision

**Before**

> **Example:** A 3½-digit DMM on the 4V range:

**After**

> **Example:** A 3¾-digit, 6000-count DMM on the 6V range:

### 2. How Many Digits Are Real?

**Before**

> A DMM showing "3.3021V" on a 3½-digit meter doesn't mean voltage is known to 0.1 mV.

**After**

> A 50,000-count meter showing "3.3021V" with a 0.05% spec knows the voltage only to about ±2 mV, not to 0.1 mV.

### 3. Practical Rules of Thumb

**Before**

> **Scope timing:** Trust to ±0.01% (50 ppm timebase)

**After**

> **Scope timing:** Trust long intervals to about ±0.01% (50 ppm timebase). On short intervals the sample spacing dominates: at 1 GS/s, 10 ns is only good to about 1 ns, or 10%

### 4. Practical Rules of Thumb

**Before**

> **Frequency:** Scope and counter agreeing within 0.1% probably agree — difference is timebase accuracy

**After**

> **Frequency:** Scope and counter should agree within their two timebase specs, typically under 0.01%. A 0.1% gap is 1000 ppm, too much for a timebase. It usually comes from the scope's coarse measurement: zoom out to cover more cycles

## What's the Actual Value?

- [ ] Checked · [`content/docs/measurement/component-testing/actual-value.md`](../../content/docs/measurement/component-testing/actual-value.md)

**Why**

- **Wrong:** "Electrolytics are −20/+80%" → ±20%. −20/+80% is Y5V ceramic *([Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf))*
- **Misleading:** "Test 1–100 nH inductors at 1 MHz" → 10 nH is only 63 mΩ at 1 MHz *(Calculation)*

### 1. Inductance Measurement

**Before**

> \| Small RF inductors (1–100 nH) \| 1 MHz+ \| Need enough frequency for measurable impedance \|

**After**

> \| Small RF inductors (1–100 nH) \| 25 MHz or more, as the datasheet states \| At 1 MHz, 10 nH is only 63 mΩ, which most LCR meters can't resolve \|

### 2. Caveats

**Before**

> - Electrolytic capacitors have -20/+80% tolerance — a 100 µF measuring 85 µF is within spec

**After**

> - Aluminum electrolytics are typically ±20% — a 100 µF measuring 85 µF is within spec, 75 µF is not. The wide -20/+80% range belongs to Y5V ceramics

## Is This Part Dead or Alive?

- [ ] Checked · [`content/docs/measurement/component-testing/dead-or-alive.md`](../../content/docs/measurement/component-testing/dead-or-alive.md)

**Why**

- **Wrong:** "A short is the commonest electrolytic failure" → Rising ESR is, according to *ESR Meter*. The matching claim about open inductors has no source *(Contradiction inside the notebook)*
- **Imprecise:** "The ohms test shows charging down to 1 nF" → 1 nF into 10 MΩ takes 10 ms. About 100 nF is the practical limit *(Calculation)*

### 1. Capacitor Quick Check

**Before**

> \| Immediately OL, no movement \| Open — capacitor is dead (or very small, < 1 nF) \|

**After**

> \| Immediately OL, no movement \| Open — capacitor is dead (or too small to see, below about 100 nF) \|

### 2. Tips

**Before**

> - Discharge capacitors before testing — residual charge can damage meters or give false readings

**After**

> - Discharge capacitors before testing — residual charge can damage meters or give false readings, and a high-voltage capacitor can kill. For the method, see [Can I Probe This Safely?]({{< relref "/docs/measurement/safety-high-energy/can-i-probe-safely" >}})

### 3. Caveats

**Before**

> - Small capacitors (< 1 nF) charge too fast for the resistance method to show movement

**After**

> - Small capacitors (below about 100 nF) charge too fast for the resistance method to show movement — 1 nF into a 10 MΩ range takes about 10 ms, and a DMM updates a few times per second

### 4. In Practice

**Before**

> - Capacitor that stays at 0 Ω is shorted — most common failure mode for electrolytics

**After**

> - Capacitor that stays at 0 Ω is shorted — dead, but not how electrolytics usually fail. They dry out, so ESR rises first, and this test doesn't show it. See [ESR Meter]({{< relref "/docs/measurement/test-instruments/esr-meter" >}})

### 5. In Practice

**Before**

> - Inductor reading OL has an open winding — most common inductor failure mode

**After**

> - Inductor reading OL has an open winding

## Is It Within Tolerance?

- [ ] Checked · [`content/docs/measurement/component-testing/within-tolerance.md`](../../content/docs/measurement/component-testing/within-tolerance.md)

**Why**

- **Wrong:** "Electrolytics are −20/+80%" → As above *([Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf))*
- **Wrong:** "A ±20% capacitor moves RC and LC corners by ±20%" → RC: +25% / −17%. LC goes as the square root: +12% / −9% *(Calculation)*

### 1. Capacitors

**Before**

> \| Aluminum electrolytic \| -20/+80% \| Dries out over time — ESR rises, capacitance drops \|

**After**

> \| Aluminum electrolytic \| ±20% \| Dries out over time — ESR rises, capacitance drops \|

### 2. When Tolerance Alone Isn't Enough

**Before**

> A ±20% capacitor shifts the corner frequency by ±20%. Calculate actual corner frequency: **f = 1 / (2π × R × C)**

**After**

> For RC, a capacitor 20% low raises the corner by 25%, and one 20% high lowers it by 17%: **f = 1 / (2π × R × C)**. For LC the frequency goes as the square root, so the same capacitor moves it by only about +12% or -9%: **f = 1 / (2π × √(L × C))**

### 3. In Practice

**Before**

> - Capacitor measuring low but within its wide tolerance (-20/+80%) may still be failing — ESR is often a better indicator than capacitance

**After**

> - Capacitor measuring low but within its tolerance (±20% for electrolytics) may still be failing — ESR is often a better indicator than capacitance

## Is This Connection Intermittent?

- [ ] Checked · [`content/docs/measurement/continuity-connections/intermittent-connection.md`](../../content/docs/measurement/continuity-connections/intermittent-connection.md)

**Why**

- **Wrong:** "MIN/MAX catches dropouts too fast for the beeper" → The beeper is faster: 1 ms against 100 ms *([Fluke 87V manual](https://www.artisantg.com/info/fluke_87v_manual_202410892419.pdf))*

### 1. Tips

**Before**

> - Use min/max recording mode if available — captures brief excursions that are too fast to hear as a beep interruption

**After**

> - Use min/max recording mode if available — it logs excursions while no one is watching. It isn't faster than the beeper: on a Fluke 87V, continuity catches opens and shorts down to 1 ms, while normal min/max needs about 100 ms. Below that, use a scope
>
> - Remove power before using continuity or resistance mode; use the scope method on a live circuit

## Is There a Short Between These Nets?

- [ ] Checked · [`content/docs/measurement/continuity-connections/short-between-nets.md`](../../content/docs/measurement/continuity-connections/short-between-nets.md)

**Why**

- **Wrong:** ""Short that remains after removing a component was in that component"" → Backwards, and the same sentence contradicts itself *(Reasoning)*
- **Misleading:** "Compare resistances to find the short" → The differences are milliohms: 25 mm of 0.25 mm trace is 50 mΩ. An ordinary DMM cannot see them *(Calculation)*

### 1. Localizing a Short

**Before**

> The reading gets lower closer to the short.

**After**

> The reading gets lower closer to the short, but only by milliohms: 25 mm of 0.25 mm trace in 1 oz copper is about 50 mΩ, and a power plane is far less. That takes a milliohm meter or 4-wire measurement. On an ordinary DMM with 0.1 Ω resolution, every point reads the same.

### 2. In Practice

**Before**

> - Short that remains after removing a suspect component was in that component; short that persists is elsewhere

**After**

> - Short that disappears after removing a suspect component was in that component; short that persists is elsewhere

## Are Clock and Data Edges Aligned?

- [ ] Checked · [`content/docs/measurement/digital-logic-protocols/clock-data-alignment.md`](../../content/docs/measurement/digital-logic-protocols/clock-data-alignment.md)

**Why**

- **Wrong:** "A few centimeters of trace adds nanoseconds" → 5 cm adds 0.3 ns *(Calculation)*

### 1. Caveats

**Before**

> - At high SPI clock rates (>10 MHz), trace length differences between SCK and data lines become significant — a few centimeters adds nanoseconds

**After**

> - At high SPI clock rates (>10 MHz), fixed delays eat the margin on MISO: the clock has to reach the slave, the slave needs its clock-to-output time from the datasheet, and the data has to travel back. Level shifters and cables add more. Trace length mismatch is small by comparison, about 0.3 ns for 5 cm

## Why Does It Fail at Higher Speeds?

- [ ] Checked · [`content/docs/measurement/digital-logic-protocols/speed-failures.md`](../../content/docs/measurement/digital-logic-protocols/speed-failures.md)

**Why**

- **Wrong:** "170 ps per cm" → 65 ps per cm. 165 ps is per inch *(Calculation from the page's 6.5 ns/m)*
- **Wrong:** "Critical length table: 15 cm at 1 ns" → 2.6 cm by the page's own rule. Every row is six times too long, on the unsafe side for the design *(Calculation)*

### 1. The Transition Point

**Before**

> **Propagation delay on FR4 PCB:** ~6.5 ns per meter (~170 ps per cm)

**After**

> **Propagation delay on FR4 PCB:** ~6.5 ns per meter (~65 ps per cm, or ~165 ps per inch)

### 2. The Transition Point

**Before**

> \| 100 ns \| > 15 m \| Not a concern on any normal PCB \|

**After**

> \| 100 ns \| > 2.5 m \| Not a concern on any normal PCB \|

### 3. The Transition Point

**Before**

> \| 10 ns \| > 1.5 m \| Might matter on long backplane buses \|

**After**

> \| 10 ns \| > 25 cm \| Matters on backplanes and cables \|

### 4. The Transition Point

**Before**

> \| 1 ns \| > 15 cm \| Matters on most PCBs — modern CMOS \|

**After**

> \| 1 ns \| > 2.5 cm \| Matters on most PCBs — modern CMOS \|

### 5. The Transition Point

**Before**

> \| 200 ps \| > 3 cm \| Matters on almost every trace \|

**After**

> \| 200 ps \| > 5 mm \| Matters on almost every trace \|

### 6. The Transition Point

**Before**

> *(nothing)*

**After**

> This is the cautious rule. A looser one, in common use, compares the rise time with the round trip and gives lengths three times longer (about 8 cm at 1 ns).

## Is This Conducted or Radiated?

- [ ] Checked · [`content/docs/measurement/noise-interference-grounding/conducted-radiated.md`](../../content/docs/measurement/noise-interference-grounding/conducted-radiated.md)

**Why**

- **Wrong:** "Above 30 MHz, radiated coupling dominates at bench distances" → The near field reaches λ/2π: 1.6 m at 30 MHz, 5 cm at 1 GHz. On a board it is nearly all near-field *(Calculation)*

### 1. The Four Coupling Mechanisms

**Before**

> \| Radiated (far-field EM) \| Through the air, antenna-to-antenna \| Dominant above ~30 MHz \| Shielding, filtering, layout \|

**After**

> \| Radiated (far-field EM) \| Through the air, antenna-to-antenna \| Matters beyond about λ/6 from the source \| Shielding, filtering, layout \|

### 2. The Four Coupling Mechanisms

**Before**

> At bench distances and PCB scales, most noise below ~30 MHz is near-field (capacitive or inductive coupling). Above ~30 MHz, radiated coupling becomes dominant.

**After**

> The boundary depends on distance as well as frequency. The near field reaches roughly λ/2π: 1.6 m at 30 MHz, 50 cm at 100 MHz, 5 cm at 1 GHz. So coupling between traces on one board is nearly always near-field (capacitive or inductive), even at hundreds of MHz, while coupling between instruments across a bench becomes radiated above about 100 MHz. The 30 MHz figure comes from EMC standards, which test conducted emissions below it and radiated emissions above it.

## EMI/EMC Reality (When the Circuit Becomes a Radio)

- [ ] Checked · [`content/docs/measurement/noise-interference-grounding/emi-emc-reality.md`](../../content/docs/measurement/noise-interference-grounding/emi-emc-reality.md)

**Why**

- **Wrong:** "1 MHz with 1 ns edges is worse than 100 MHz with 10 ns edges" → The second clock cannot exist: its period is 10 ns. Above the knee, harmonics scale as clock frequency over rise time *(Calculation)*
- **Imprecise:** "A series resistor slows edges without affecting timing" → It adds delay: 100 Ω into 15 pF is 1.5 ns *(Calculation)*

### 1. Why Fast Edges Cause RF Behavior

**Before**

> Harmonic content extends up to:

**After**

> Harmonic content stays strong up to roughly:

### 2. Why Fast Edges Cause RF Behavior

**Before**

> **f_knee ≈ 0.35 / t_rise**

**After**

> **f ≈ 0.35 / t_rise**

### 3. Why Fast Edges Cause RF Behavior

**Before**

> A 1 MHz signal with 1 ns edges produces more high-frequency EMI than a 100 MHz signal with 10 ns edges.

**After**

> (Some texts use a slightly higher "knee" of 0.5 / t_rise.) A 1 MHz signal with 1 ns edges reaches just as high as a 100 MHz clock with the same edges. The clock rate still matters: well above that point each harmonic scales with clock frequency divided by rise time, so slowing the edges tenfold helps as much as slowing the clock tenfold.

### 4. Why Fast Edges Cause RF Behavior

**Before**

> Adding a series resistor (22–100 Ohm) to a digital output slows the edge without affecting logic timing.

**After**

> Adding a series resistor (22–100 Ohm) to a digital output slows the edge, at the cost of a small delay (100 Ohm into 15 pF is about 1.5 ns). That rarely matters except on fast buses.

### 5. High-Value First Moves

**Before**

> *(nothing)*

**After**

> Check timing on fast buses.

## Where Is This Noise Coming From?

- [ ] Checked · [`content/docs/measurement/noise-interference-grounding/noise-source.md`](../../content/docs/measurement/noise-interference-grounding/noise-source.md)

**Why**

- **Wrong:** "Supply frequency means conducted, clock frequency radiated, data-dependent ground bounce" → Frequency identifies the source, not the path. The page says so itself *(Same page, Tips)*
- **Wrong:** "A loop probe peaks when perpendicular to the current" → It peaks when the loop lies in line with the trace. Perpendicular is the null *(Geometry of the field around a wire)*
- **Misleading:** "Noise at 50/60 Hz is magnetic coupling" → Often electric: 1 pF to 120 V mains puts 0.45 V on a 10 MΩ node. Also on *Ground Loop* and *Harmonics* *(Calculation)*
- **Misleading:** "For 100/120 Hz ripple, check capacitor ESR" → Check capacitance first: 1000 µF is 1.3 Ω at 120 Hz against tens of milliohms of ESR. The ripple is a sawtooth, not a sine *(Calculation; [Panasonic FR series](https://sy-dep-epc-lpc.web.cern.ch/components/datasheets/epc-lpc%20(converters)/FR-A-Electrolytic-Capacitor-(PANASONIC).pdf))*

### 1. Characterizing the Noise

**Before**

> \| Smooth sine wave at 50/60 Hz \| Mains magnetic coupling (transformer, ground loop) \|

**After**

> \| Smooth sine wave at 50/60 Hz \| Mains pickup — magnetic (transformer, ground loop) or electric-field (high-impedance or open input) \|

### 2. Characterizing the Noise

**Before**

> \| Sine at 100/120 Hz \| Full-wave rectifier ripple — power supply issue \|

**After**

> \| Sawtooth at 100/120 Hz \| Full-wave rectifier ripple — power supply issue \|

### 3. Near-Field Probes for Localization

**Before**

> Rotate the H-field probe — it's directional (maximum when perpendicular to current flow).

**After**

> Rotate the H-field probe — it's directional. The signal peaks when the plane of the loop lies in line with the trace, so that the field circling the trace passes through the loop, and nearly vanishes when the loop is turned across it.

### 4. In Practice

**Before**

> - Noise at exactly 50/60 Hz indicates mains magnetic coupling — check for ground loops or proximity to transformers

**After**

> - Noise at exactly 50/60 Hz indicates mains coupling. On a high-impedance node it is often electric-field pickup, which shielding or a lower impedance fixes: 1 pF to 120V wiring puts about 0.45V across 10 MΩ. On low-impedance circuits, suspect ground loops or nearby transformers

### 5. In Practice

**Before**

> - Noise at 100/120 Hz indicates power supply rectifier ripple — check bulk capacitor ESR

**After**

> - Noise at 100/120 Hz indicates power supply rectifier ripple — check bulk capacitance first. 1000 µF is about 1.3 Ω at 120 Hz, far more than its ESR. ESR matters for ripple at switching frequencies

### 6. In Practice

**Before**

> The correlation pattern reveals the coupling mechanism: supply frequency means conducted, clock frequency means radiated, and data-dependent means ground bounce.

**After**

> The correlation identifies the source, not the path: any of the three can be conducted or coupled through the air. Moving, shielding, or filtering one thing at a time is what separates them.

## Does Shielding / Rerouting Fix It?

- [ ] Checked · [`content/docs/measurement/noise-interference-grounding/shielding-rerouting.md`](../../content/docs/measurement/noise-interference-grounding/shielding-rerouting.md)

**Why**

- **Wrong:** "100 nF works best at 5–10 MHz, 10 nF at 15–30, 1 µF at 1–3" → About 16–25, 50–80 and 5–8 MHz for surface-mount parts *([AVX X7R](https://www.komponenten.es.aau.dk/fileadmin/komponenten/Data_Sheet/Generelle/X7R.pdf): 100 nF dips near 17 MHz; calculation)*
- **Misleading:** "Parallel several capacitor values for broadband filtering" → Can create anti-resonance peaks *(*Decoupling at RF*; *EMI/EMC Reality*, Caveats)*

### 1. Filtering Experiments

**Before**

> - 100 nF: low impedance around 5–10 MHz
>
> - 10 nF: low impedance around 15–30 MHz
>
> - 1 µF: low impedance around 1–3 MHz

**After**

> - 1 µF: lowest impedance around 5–8 MHz
>
> - 100 nF: lowest impedance around 16–25 MHz
>
> - 10 nF: lowest impedance around 50–80 MHz
>
> These are for surface-mount ceramics with 0.4–1 nH of inductance. Leaded parts and long connections resonate several times lower.

### 2. Tips

**Before**

> - Use multiple capacitor values in parallel for broadband filtering (1 µF + 100 nF + 1 nF)

**After**

> - Several capacitors in parallel can widen the filtering, but mixing values can create an anti-resonance peak between them. Several of the same value in small packages is often safer — measure to find out

## Is Current Draw Expected?

- [ ] Checked · [`content/docs/measurement/power-rails-supplies/current-draw.md`](../../content/docs/measurement/power-rails-supplies/current-draw.md)

**Why**

- **Wrong:** "Meter shunts are 0.1–1 Ω on low ranges" → About 2 Ω on mA and 100 Ω on µA ranges *([Fluke 87V specifications](https://www.farnell.com/datasheets/2830418.pdf))*

### 1. Caveats

**Before**

> - DMM current shunt adds resistance (often 0.1–1 Ω on low ranges) — this drops voltage and can affect circuit behavior

**After**

> - DMM current shunt adds resistance (about 2 Ω on mA ranges and 100 Ω on µA ranges for a typical handheld) — this drops voltage and can affect circuit behavior

## Am I Loading the Circuit?

- [ ] Checked · [`content/docs/measurement/probing-technique/circuit-loading.md`](../../content/docs/measurement/probing-technique/circuit-loading.md)

**Why**

- **Wrong:** "Source below 1/10 of the meter impedance keeps error under 1%" → It gives 9%. 1% needs 1/100, or 100 kΩ. The page's own table shows this *(Calculation)*
- **Wrong:** "A 100 kΩ source with a 15 pF probe attenuates audio" → 0.15 dB at 20 kHz *(Calculation)*
- **Imprecise:** "pH probes are 10 MΩ, so the meter reads half" → 10 MΩ to 1 GΩ, so it may read almost nothing *([TI LMP7721](https://www.ti.com/lit/ds/symlink/lmp7721.pdf))*

### 1. DMM Resistive Loading

**Before**

> \| 10 MΩ (piezo, pH probe) \| 50% \| Reading is half of actual \|

**After**

> \| 10 MΩ (some piezo sensors) \| 50% \| Reading is half of actual \|
>
> \| 100 MΩ (typical range for a pH probe) \| 91% \| Reading is ~9% of actual — needs a high-impedance buffer \|

### 2. DMM Resistive Loading

**Before**

> **Rule of thumb:** Source impedance should be less than 1/10th of the meter's input impedance for < 1% loading error. For a 10 MΩ DMM, that means source Z < 1 MΩ.

**After**

> **Rule of thumb:** Source impedance should be less than 1/100th of the meter's input impedance for < 1% loading error. For a 10 MΩ DMM, that means source Z < 100 kΩ. At 1/10th, the error is already 9%.

### 3. Oscilloscope Loading

**Before**

> \| 100 kΩ \| 15 pF \| 106 kHz \| Severe — audio frequencies and above are attenuated \|

**After**

> \| 100 kΩ \| 15 pF \| 106 kHz \| Severe — rolls off above 100 kHz (audio is still fine: 0.15 dB at 20 kHz) \|

### 4. Tips

**Before**

> - For source impedance < 1/10th of meter input impedance, loading error is < 1%

**After**

> - For source impedance < 1/100th of meter input impedance, loading error is < 1%

## Is My Ground Connection Adding Artifacts?

- [ ] Checked · [`content/docs/measurement/probing-technique/ground-connection.md`](../../content/docs/measurement/probing-technique/ground-connection.md)

**Why**

- **Wrong:** "Ringing that changes frequency with the ground lead is partly real" → That is the mark of the probe: the lead sets the frequency *(Calculation: 106 to 150 MHz for half the lead)*
- **Imprecise:** "The lead's impedance peaks at resonance" → It is a series resonance: the response peaks *(Circuit theory)*

### 1. Ground Lead Inductance

**Before**

> At the resonant frequency, the ground lead's impedance peaks, and any fast edge excites this resonance.

**After**

> This is a series resonance: at that frequency the scope's response peaks, and any fast edge excites it.

### 2. In Practice

**Before**

> - Ringing that changes frequency when the ground lead is changed indicates a mix — some real, some probe-induced

**After**

> - Ringing that changes frequency when the ground lead is changed is probe-induced — the lead's inductance sets the frequency, about 106 MHz for a 6" lead and 150 MHz for a 3" one. If a second ringing stays at a fixed frequency through the change, that part is real

## Is This Stage Adding Distortion or Clipping?

- [ ] Checked · [`content/docs/measurement/signals-waveforms/distortion-clipping.md`](../../content/docs/measurement/signals-waveforms/distortion-clipping.md)

**Why**

- **Wrong:** "Slew limiting rounds the edges" → It makes straight ramps, and turns a sine into a triangle. Rounding is limited bandwidth *(Definition of slew rate)*
- **Wrong:** "AC coupling can hide clipping" → Flat tops stay flat. What is lost is which voltage they sit at *(Reasoning)*
- **Misleading:** "Sample at 5× the signal frequency" → That reaches only the second harmonic. The fifth needs more than 10× *(Nyquist)*

### 1. Visual Distortion Check

**Before**

> \| Rounded edges on what should be sharp \| Slew-rate limiting — the output stage can't change voltage fast enough \|

**After**

> \| Straight sloping ramps where edges should be steep, or a sine turning into a triangle \| Slew-rate limiting — the output stage can't change voltage fast enough. Gets worse with amplitude \|
>
> \| Rounded edges on what should be sharp \| Limited bandwidth — looks the same at any amplitude \|

### 2. Tips

**Before**

> - Use DC coupling when checking for clipping — AC coupling can make a clipped signal look non-clipped by shifting the DC level

**After**

> - Use DC coupling when checking for clipping — flat tops still show with AC coupling, but not which voltage they sit at, so they can't be compared to the supply rails

### 3. Tips

**Before**

> - Ensure digital scope sample rate is at least 5× the signal frequency — aliasing can make a clean signal look distorted

**After**

> - Set the sample rate well above twice the highest harmonic of interest — at least 10× the signal frequency just to reach the fifth harmonic, and more in practice. Aliasing can make a clean signal look distorted

## Where in the Chain Does It Go Wrong?

- [ ] Checked · [`content/docs/measurement/signals-waveforms/signal-tracing.md`](../../content/docs/measurement/signals-waveforms/signal-tracing.md)

**Why**

- **Wrong:** "Op-amp inputs at the negative rail mean it lost its positive supply" → Normal for a grounded single-supply stage *([TI LM358](https://www.ti.com/lit/ds/symlink/lm358.pdf): input range includes V−)*
- **Misleading:** "Inject a signal at each stage" → Needs a DC-blocking capacitor, or the generator's 50 Ω shifts the bias and sees the stage's DC *(Reasoning)*

### 1. DC Bias Check

**Before**

> An op-amp with both inputs at the same voltage as the negative rail has lost its positive supply.

**After**

> An op-amp whose inputs differ by more than a few millivolts while its output sits at a rail isn't controlling its loop: check its supply pins, then the feedback path.

### 2. Caveats

**Before**

> *(nothing)*

**After**

> - Inject through a DC-blocking capacitor rated above the stage's DC voltage — otherwise the generator's 50 Ω output pulls the bias point away, and the stage's DC can damage the generator

## Frequency Counter

- [ ] Checked · [`content/docs/measurement/test-instruments/frequency-counter.md`](../../content/docs/measurement/test-instruments/frequency-counter.md)

**Why**

- **Wrong:** "Rubidium and cesium are 0.0001 ppb, both primary standards" → Rubidium is 0.05 ppb and ages; cesium 0.0005 ppb. Only cesium is primary *([SRS FS725](https://www.thinksrs.com/downloads/pdfs/catalog/FS725c.pdf); [5071A](https://ilrs.gsfc.nasa.gov/docs/timing/HP5071A.pdf))*
- **Wrong:** "47 ppm high means 1 pF too little load" → Typically 9–25 ppm per pF, so 2–5 pF *(Calculation)*
- **Wrong:** "1.6% baud error breaks long packets" → A UART resynchronizes on every start bit. The drift is 15% of a bit per frame, within tolerance *(Calculation; *UART*)*

### 1. Timebase Hierarchy

**Before**

> \| GPS-disciplined (GPSDO) \| ±0.001 ppb \| Excellent (long-term) \| Minutes (lock time) \| Transfers atomic standard accuracy \|
>
> \| Rubidium/Cesium \| ±0.0001 ppb or better \| Excellent \| Varies \| Primary standards \|

**After**

> \| Rubidium \| ±0.05 ppb when shipped \| Excellent short-term, ages about 0.05 ppb per month \| Minutes \| Secondary standard, needs occasional calibration \|
>
> \| GPS-disciplined (GPSDO) \| About ±0.001 ppb averaged over a day \| Excellent long-term, worse over seconds \| Minutes to hours \| Transfers atomic standard accuracy \|
>
> \| Cesium \| ±0.0005–0.001 ppb \| Excellent, no aging \| Varies \| Primary standard \|

### 2. In Practice

**Before**

> - An MCU that runs slightly slow or fast may have a crystal pulled off frequency by wrong load capacitors — the counter quantifies the error (e.g., "47 ppm high suggests ~1 pF too little load capacitance")

**After**

> - An MCU that runs slightly slow or fast may have a crystal pulled off frequency by wrong load capacitors — the counter quantifies the error (e.g., "47 ppm high suggests 2–5 pF too little load capacitance", since typical crystals shift by 9–25 ppm per pF, more at low load capacitance)

### 3. In Practice

**Before**

> - For UART bit rate issues, measure the actual baud rate clock — a 115200 baud that's actually 117000 baud (1.6% error) will cause bit errors at long packet lengths

**After**

> - For UART bit rate issues, measure the actual baud rate clock — a 115200 baud that's actually 117000 baud (1.6% error) uses up about 15% of a bit by the end of each byte. That works on its own, and packet length doesn't matter because the receiver resynchronizes on every start bit, but it fails if the other end is off by a few percent the opposite way

## LCR Meter / Component Tester

- [ ] Checked · [`content/docs/measurement/test-instruments/lcr-meter.md`](../../content/docs/measurement/test-instruments/lcr-meter.md)

**Why**

- **Wrong:** "10 µF at 1 kHz may be 4 µF at 100 kHz from dielectric rolloff" → X7R loses about 7%. DC bias does the rest *([AVX X7R](https://www.komponenten.es.aau.dk/fileadmin/komponenten/Data_Sheet/Generelle/X7R.pdf))*
- **Wrong:** "Series and parallel models agree at intermediate impedance" → They agree when loss is low: C_s = C_p(1 + D²) *(Circuit theory)*
- **Misleading:** "Connect the capacitor and measure" → Never says to discharge it first *(Reasoning)*

### 1. Key Specs and What They Mean

**Before**

> \| Test frequencies \| Available frequencies for measurement (fixed spots or continuous range) \| More frequencies enable characterization across the operating range. A cap that measures 10 µF at 1 kHz might measure 4 µF at 100 kHz due to dielectric rolloff \|

**After**

> \| Test frequencies \| Available frequencies for measurement (fixed spots or continuous range) \| More frequencies enable characterization across the operating range. An X7R ceramic typically loses about 7% between 1 kHz and 100 kHz; aluminum electrolytics usually lose more \|

### 2. When DMM Capacitance Mode Is Not Enough

**Before**

> - **The component operates at a different frequency than the DMM tests at.** A Class II ceramic cap (X7R, X5R) loses significant capacitance at higher frequencies and with applied DC bias. The DMM says "10 µF" but at 100 kHz under 5V bias, it might be 3 µF.

**After**

> - **The component operates at a different frequency than the DMM tests at.** Electrolytics lose capacitance as frequency rises. Class II ceramics (X7R, X5R) lose only a few percent, but much more with applied DC bias: the DMM says "10 µF", but under 5V bias it might be 3–4 µF.

### 3. Gotchas and Limits

**Before**

> - **Series vs parallel mode gives different numbers for the same component.** This is not an error — it is two different equivalent-circuit models of the same impedance. Use series mode for low-impedance components (ESR < ~10Ω, large caps, small inductors) and parallel mode for high-impedance components (ESR > ~10 kΩ, small caps, large inductors). At intermediate impedances, both models give similar results.

**After**

> - **Discharge capacitors first.** A charged capacitor dumps its energy into the meter's input and can destroy it. For anything from a power supply, discharge through a resistor and check with a voltmeter before connecting.
>
> - **Series vs parallel mode gives different numbers for the same component.** This is not an error — it is two different equivalent-circuit models of the same impedance. Use series mode for low-impedance components (\|Z\| below ~10Ω: large caps, small inductors) and parallel mode for high-impedance components (\|Z\| above ~10 kΩ: small caps, large inductors). How far the two differ depends on loss, not impedance: C_series = C_parallel × (1 + D²), so at D = 0.1 they agree within 1%.

## Logic Analyzer

- [ ] Checked · [`content/docs/measurement/test-instruments/logic-analyzer.md`](../../content/docs/measurement/test-instruments/logic-analyzer.md)

**Why**

- **Wrong:** "A 1.4 V threshold on 1.8 V logic reads stuck high" → The risk is highs being missed, so stuck low *(Reasoning)*
- **Wrong:** "12 MSa/s on a 10 MHz clock is just above Nyquist" → Below it. Nyquist needs over 20 MSa/s *(Nyquist)*
- **Misleading:** "Connect and capture" → Omits input voltage limits, and that a USB analyzer ties the circuit's ground to the PC *(Reasoning)*

### 1. Gotchas and Limits

**Before**

> - **Threshold selection matters:** Setting the threshold wrong silently corrupts the capture. If the logic analyzer is set for 5V logic (1.4V threshold) but the circuit uses 1.8V logic (0.9V threshold), signals that are valid 1.8V logic levels will read as random noise or stuck-high.
>
> - **Sample rate vs data rate:** Capturing a 10 MHz SPI clock at 12 MSa/s (barely above Nyquist) produces aliasing — the captured clock may appear to have irregular timing or missing edges. Use at least 4× the clock rate for reliable timing and 10× for accurate pulse width measurement.

**After**

> - **Threshold selection matters:** Setting the threshold wrong silently corrupts the capture. If the logic analyzer is set for 5V logic (1.4V threshold) but the circuit uses 1.8V logic (0.9V threshold), there is only 0.4V of margin at best, so a slightly low or loaded high level drops below the threshold and the channel shows missing pulses or reads stuck low.
>
> - **Sample rate vs data rate:** Capturing a 10 MHz SPI clock at 12 MSa/s (below the 20 MSa/s Nyquist minimum) produces aliasing — the captured clock may appear to have irregular timing or missing edges. Use at least 4× the clock rate for reliable timing and 10× for accurate pulse width measurement.
>
> - **Input voltage and ground:** Check the maximum input voltage. Some low-cost analyzers accept little more than 5V, so RS-232 (±12V) or a motor supply can destroy them. A USB analyzer also ties the circuit's ground to the PC's, and through a desktop PC to earth. Never connect one to a circuit that isn't isolated from mains; use a USB isolator where grounds differ.

## Is This Clock at the Right Frequency?

- [ ] Checked · [`content/docs/measurement/time-frequency-spectrum/clock-frequency.md`](../../content/docs/measurement/time-frequency-spectrum/clock-frequency.md)

**Why**

- **Wrong:** "Over 1000 ppm or 1% off: wrong load capacitors" → Going from 18 to 8 pF moves a typical crystal about 170 ppm. 1% is another crystal or an internal RC oscillator *(Calculation: 10 fF motional, 5 pF shunt)*
- **Imprecise:** "Period is more accurate than frequency" → They are the same measurement. More cycles is what helps *(Arithmetic)*

### 1. Oscilloscope Frequency Measurement

**Before**

> For better accuracy, measure period (scope counts time between edges) and calculate frequency: […] Measure over multiple cycles if the scope allows — averaging reduces noise in the measurement.

**After**

> Frequency and period are the same measurement: […] What improves accuracy is timing many cycles at once, because the error in placing each end is spread over a longer interval.

### 2. Checking Specific Oscillator Types

**Before**

> If way off (> 1000 ppm), the crystal may have been damaged or load capacitors are wrong values.

**After**

> Wrong load capacitors shift the frequency by tens to a few hundred ppm: going from 18 pF to 8 pF moves a typical crystal by about 170 ppm. If it is way off (> 1000 ppm), suspect a wrong or damaged crystal, or a chip running from its internal RC oscillator instead.

### 3. Tips

**Before**

> - For better accuracy, measure period and calculate frequency — scope counts time between edges directly

**After**

> - For better accuracy, fit many cycles on the screen and time across all of them

### 4. In Practice

**Before**

> - Frequency off by a large amount (>1%) on a crystal oscillator indicates wrong crystal, wrong load capacitors, or crystal damage

**After**

> - Frequency off by a large amount (>1%) on a crystal oscillator indicates wrong crystal, crystal damage, or a fallback to an internal RC oscillator — load capacitors can't pull a crystal that far

## Is There Jitter, and Where Is It From?

- [ ] Checked · [`content/docs/measurement/time-frequency-spectrum/jitter.md`](../../content/docs/measurement/time-frequency-spectrum/jitter.md)

**Why**

- **Wrong:** "A PLL cleans input jitter within its loop bandwidth" → Backwards: it follows the input inside the bandwidth and filters outside it *([TI SCAA113](https://www.ti.com/lit/pdf/scaa113); *Clocks*)*
- **Wrong:** "Triggering on the preceding edge shows cycle-to-cycle jitter" → It shows period jitter *(Same page, definitions)*
- **Misleading:** "Trigger on the edge and read the width of the band" → The trigger edge itself looks clean. Read a later edge *(Reasoning)*

### 1. Measuring Jitter

**Before**

> Let the display accumulate — edges spread into a "band" showing the jitter distribution.

**After**

> The edge that triggers always looks clean, because the scope lines it up on every sweep. Look at the next rising edge for period jitter, or many cycles later for accumulated jitter. Let the display accumulate — that edge spreads into a "band" showing the jitter distribution.

### 2. Tips

**Before**

> - Trigger on the immediately preceding edge to see cycle-to-cycle jitter — triggering on one edge and observing subsequent edges accumulates jitter

**After**

> - Trigger on one edge and look at the next to see period jitter; edges further away show accumulated jitter. Cycle-to-cycle jitter compares neighboring periods, so it needs a statistics or jitter function, not persistence

### 3. Caveats

**Before**

> - A PLL cleans up input jitter within its loop bandwidth but adds its own jitter (VCO phase noise) outside its loop bandwidth

**After**

> - A PLL follows its input inside the loop bandwidth, so slow input jitter passes straight through; it filters out input jitter faster than that. Its own VCO noise is the reverse: suppressed inside the loop bandwidth, dominant outside it. That is why jitter cleaners use a narrow loop and a quiet VCO

## What's the Rise/Fall Time?

- [ ] Checked · [`content/docs/measurement/time-frequency-spectrum/rise-fall-time.md`](../../content/docs/measurement/time-frequency-spectrum/rise-fall-time.md)

**Why**

- **Wrong:** "The −3 dB knee is 0.5/t_rise" → The −3 dB point is 0.35/t_rise. The knee is 0.5/t_rise. The two are used as one across four pages *(Keysight 5989-5733EN, as above)*

### 1. Rise Time and EMI

**Before**

> The -3 dB "knee" frequency of a digital signal is: **f_knee ≈ 0.5 / t_rise**

**After**

> The "knee" frequency of a digital signal, above which its spectrum falls off faster, is: **f_knee ≈ 0.5 / t_rise**. This is a little higher than the -3 dB bandwidth of a system with the same rise time, 0.35 / t_rise. Some texts, and some pages here, use 0.35 for both; either is good enough for judging which band is at risk.

## What's the THD / Noise Floor?

- [ ] Checked · [`content/docs/measurement/audio-analog/thd-noise-floor.md`](../../content/docs/measurement/audio-analog/thd-noise-floor.md)

**Why**

- **Misleading:** "Drive full scale and probe the output" → Says nothing about a dummy load, or that neither speaker terminal of a bridge-tied amplifier is ground, so a scope clip shorts one half *(Reasoning)*

### 1. Caveats

**Before**

> *(nothing)*

**After**

> - **Power amplifiers need a dummy load and a ground check** — full-scale sine waves can burn out a speaker, so use a load resistor rated for the power. On a bridge-tied (BTL) output, common in Class D and car amplifiers, neither speaker terminal is ground: an earthed scope clip on either one can short half the output stage. Use a differential probe, or two channels and CH1 − CH2 with both clips on circuit ground

## Is This Joint Making Contact?

- [ ] Checked · [`content/docs/measurement/continuity-connections/joint-contact.md`](../../content/docs/measurement/continuity-connections/joint-contact.md)

**Why**

- **Misleading:** "Measure joints in continuity or ohms mode" → Never says to remove power first *([Fluke 87V manual](https://www.artisantg.com/info/fluke_87v_manual_202410892419.pdf): "turn circuit power off")*

### 1. Tips

**Before**

> *(nothing)*

**After**

> - Remove power and let capacitors discharge first — continuity and ohms modes drive their own current, so any voltage in the circuit gives false readings and can damage the meter

## Is the Device ACKing / Responding?

- [ ] Checked · [`content/docs/measurement/digital-logic-protocols/device-responding.md`](../../content/docs/measurement/digital-logic-protocols/device-responding.md)

**Why**

- **Misleading:** "NACK on data bytes means a problem" → A controller always NACKs the last byte of a read *([TI SLVA704](https://embedded.fel.cvut.cz/sites/default/files/kurzy/ETC22/Prednasky_ETC22_D/slva704___Understanding_IIC_Bus_I2C_.pdf))*
- **Imprecise:** "Logic analyzers have fixed thresholds" → Many are adjustable *(*Logic Analyzer*)*

### 1. Protocol Decode

**Before**

> *(nothing)*

**After**

> \| Last byte of a read + NACK \| Normal — the master NACKs the final byte to tell the device to stop sending \|

### 2. Logic Analyzer for Extended Capture

**Before**

> Logic analyzers have fixed voltage thresholds — they don't show analog signal quality.

**After**

> Logic analyzers compare each input to a single threshold (fixed on cheap ones, adjustable on others) — they don't show analog signal quality.

### 3. In Practice

**Before**

> - I2C ACK on address but NACK on data bytes indicates device communication but register access problem

**After**

> - I2C ACK on address but NACK on written data bytes indicates device communication but register access problem. A NACK on the last byte of a read is normal

## Are Logic Levels Correct for This Voltage Domain?

- [ ] Checked · [`content/docs/measurement/digital-logic-protocols/logic-levels.md`](../../content/docs/measurement/digital-logic-protocols/logic-levels.md)

**Why**

- **Misleading:** "Covers 3.3 V driving 5 V only" → The other direction can destroy a 3.3 V input that is not 5 V tolerant *(Reasoning)*
- **Imprecise:** "Threshold table at 5 V and 1.8 V" → Mixes conditions. 4.4 V is at 4.5 V supply and 20 µA; HC V_IL is 1.35 V at 4.5 V; 1.2 V is at 1.65 V supply *([TI SN74HC04](https://www.ti.com/lit/ds/symlink/sn74hc04.pdf); [TI SN74LVC1G04](https://www.ti.com/lit/ds/symlink/sn74lvc1g04.pdf))*

### 1. Common Logic Families

**Before**

> \| 5V CMOS (HC/HCT) \| 5V \| 4.4V \| 0.1V \| 3.5V (HC) / 2.0V (HCT) \| 1.0V (HC) / 0.8V (HCT) \|

**After**

> \| 5V CMOS (HC/HCT) \| 4.5V \| 4.4V (20 µA load) \| 0.1V (20 µA load) \| 3.15V (HC) / 2.0V (HCT) \| 1.35V (HC) / 0.8V (HCT) \|

### 2. Common Logic Families

**Before**

> \| 1.8V LVCMOS \| 1.8V \| 1.2V \| 0.45V \| 1.17V \| 0.63V \|

**After**

> \| 1.8V LVCMOS \| 1.8V \| 1.2V (at 1.65V supply) \| 0.45V \| 1.17V \| 0.63V \|

### 3. Common Logic Families

**Before**

> *(nothing)*

**After**

> These are typical limits. The load and supply voltage change them, so check the datasheet. HC inputs scale with the supply: about 70% of VCC for high and 30% for low, or 3.5V and 1.5V at 5V.

### 4. Level Shifting: 3.3V to 5V

**Before**

> *(nothing)*

**After**

> **The other direction can do damage.** A 5V output driving a 3.3V input that isn't 5V tolerant exceeds the input's maximum rating and pushes current through its protection diode into the 3.3V rail. Check the datasheet for "5V tolerant" on that specific pin; otherwise use a divider, a level shifter, or a buffer with 5V-tolerant inputs.

## Is My Probe Bandwidth Sufficient?

- [ ] Checked · [`content/docs/measurement/probing-technique/probe-bandwidth.md`](../../content/docs/measurement/probing-technique/probe-bandwidth.md)

**Why**

- **Misleading:** "A 5 ns edge needs 500 MHz" → 190 MHz gives 3%. The 5× rule belongs to the clock frequency, not the knee *([Keysight 5989-5733EN](https://xdevs.com/doc/HP_Agilent_Keysight/5989-5733EN%20English%20_%202014-04-23%20_%20PDF%202.72%20MB%20c20140920%20%5B13%5D.pdf))*
- **Imprecise:** "Over 60% low at twice the bandwidth" → 55% single-pole, 75% Gaussian *(Calculation)*

### 1. What Bandwidth Means

**Before**

> \| 2x BW \| > 60% \| Bad — signal barely visible, shape is wrong \|

**After**

> \| 2x BW \| > 55% \| Bad — signal barely visible, shape is wrong \|

### 2. What Bandwidth Means

**Before**

> **Rule of thumb (5x):** For accurate amplitude measurements, system bandwidth should be at least 5x the signal's highest significant frequency component.

**After**

> **Rule of thumb (5x):** For accurate amplitude on a sine wave, system bandwidth should be at least 5x its frequency. For a clock whose edges are unknown, 5x the clock frequency is a starting point. When the rise time is known, use it instead, as below.

### 3. Rise Time and Bandwidth

**Before**

> A 10 MHz square wave with 5 ns rise time has frequency content up to ~100 MHz. Accurate measurement requires 500 MHz of bandwidth — not 50 MHz.

**After**

> A 10 MHz square wave with 5 ns rise time has frequency content up to ~100 MHz, so the clock-rate rule's 50 MHz isn't enough. The knee already accounts for the edge, so it doesn't need another factor of 5. For a scope with a Gaussian response, Keysight gives:
>
> \| Rise time error \| Bandwidth needed \| For a 5 ns edge \|
>
> \|-----------------\|------------------\|-----------------\|
>
> \| 20% \| 1.0 × f_knee \| 100 MHz \|
>
> \| 10% \| 1.3 × f_knee \| 130 MHz \|
>
> \| 3% \| 1.9 × f_knee \| 190 MHz \|

### 4. Tips

**Before**

> - Use the 5x rule: system bandwidth should be at least 5x the highest frequency of interest

**After**

> - Use the 5x rule for sine waves: system bandwidth should be at least 5x the frequency of interest

### 5. Tips

**Before**

> - For rise time measurements, calculate the signal's f_knee (0.5 / t_rise) and ensure 5x that bandwidth

**After**

> - For rise time measurements, calculate the signal's f_knee (0.5 / t_rise) and aim for about 2x that bandwidth

## Bench Power Supply

- [ ] Checked · [`content/docs/measurement/test-instruments/bench-power-supply.md`](../../content/docs/measurement/test-instruments/bench-power-supply.md)

**Why**

- **Misleading:** "A short in CC mode means no smoke" → The output capacitor dumps first: 0.45 J for 1000 µF at 30 V. USB ports are not unlimited sources either *(Calculation)*
- **Misleading:** "Combine channels in series for more voltage" → Omits that two 60 V channels make 120 V DC, a shock hazard *(Calculation)*

### 1. What It Does

**Before**

> A short circuit across a bench supply in CC mode just means the supply drops to near-zero volts at the set current — no smoke, no blown traces. The same short across a USB port or battery delivers whatever current the source can push, limited only by wire resistance.

**After**

> A short circuit across a bench supply in CC mode means the supply drops to near-zero volts at the set current, which usually saves the traces. It isn't instant, though: the supply's output capacitor empties into the fault first, whatever the limit is set to. 1000 µF at 30V holds 0.45 J, enough to destroy a small LED or IC. The same short across a battery delivers whatever current the cell can push, limited only by its internal resistance and the wiring.

### 2. Gotchas and Limits

**Before**

> *(nothing)*

**After**

> In series the voltages add: two 60V channels make 120V DC, which is a shock hazard, and the total must stay within the supply's rating to earth.

## What's the Actual Bandwidth Here?

- [ ] Checked · [`content/docs/measurement/time-frequency-spectrum/actual-bandwidth.md`](../../content/docs/measurement/time-frequency-spectrum/actual-bandwidth.md)

**Why**

- **Misleading:** "Get bandwidth from the step response" → Only for a small step. At 0.3 V/µs, a 5 V step suggests 26 kHz whatever the bandwidth *([TI LM358](https://www.ti.com/lit/ds/symlink/lm358.pdf); calculation)*

### 1. Step Response Method

**Before**

> *(nothing)*

**After**

> Keep the step small. If the output is limited by slew rate, the rise time says nothing about bandwidth: at 0.3 V/µs, a 5V step takes 13 µs from 10% to 90%, which would suggest 26 kHz whatever the real figure. To check, halve the amplitude. If the rise time halves too, that is slewing.

## Is This Bus Communicating?

- [ ] Checked · [`content/docs/measurement/digital-logic-protocols/bus-activity.md`](../../content/docs/measurement/digital-logic-protocols/bus-activity.md)

**Why**

- **Imprecise:** "Clock without data means the target is not responding" → Only on MISO. On I2C the controller sends the address itself *(Reasoning)*

### 1. In Practice

**Before**

> - Clock toggling but data flat indicates the master is sending clock but the slave isn't responding — check slave power, address, and CS

**After**

> - Clock toggling but SPI MISO flat indicates the slave isn't responding — check slave power and CS. MOSI flat, or I2C SDA stuck high while SCL toggles, points at the master or its wiring instead, because the master sends the address itself

## Is Voltage Correct Under Load?

- [ ] Checked · [`content/docs/measurement/power-rails-supplies/voltage-correct-under-load.md`](../../content/docs/measurement/power-rails-supplies/voltage-correct-under-load.md)

**Why**

- **Imprecise:** "A static drop can mean too little bulk capacitance" → Only if rectifier ripple dips into dropout *(Reasoning)*

### 1. Static Regulation Check

**Before**

> - **Noticeable drop:** Regulator may be near dropout, trace resistance may be high, or bulk capacitance insufficient

**After**

> - **Noticeable drop:** Regulator may be near dropout, or trace resistance may be high. Too little bulk capacitance shows here only if rectifier ripple dips into dropout

## What Harmonics Are Present?

- [ ] Checked · [`content/docs/measurement/time-frequency-spectrum/harmonics.md`](../../content/docs/measurement/time-frequency-spectrum/harmonics.md)

**Why**

- **Imprecise:** "Flat-top has wider bins" → Bin width is set by record length. The peak is wider *(FFT definition)*

### 1. Oscilloscope FFT

**Before**

> - **Flat-top:** Best amplitude accuracy, wider frequency bins

**After**

> - **Flat-top:** Best amplitude accuracy, but wider peaks, so close frequencies merge

### 2. Identifying Specific Artifacts

**Before**

> Strong 50/60 Hz indicates magnetic coupling (ground loop, transformer leakage).

**After**

> Strong 50/60 Hz indicates a ground loop, a transformer's leakage field, or electric-field pickup on a high-impedance node.

### 3. In Practice

**Before**

> - Strong 50/60 Hz and harmonics indicate mains-related coupling — either ground loop or magnetic pickup

**After**

> - Strong 50/60 Hz and harmonics indicate mains-related coupling — ground loop, magnetic pickup, or electric-field pickup on a high-impedance node
