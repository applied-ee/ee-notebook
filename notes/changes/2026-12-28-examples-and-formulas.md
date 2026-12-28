# Before and After: Invented Measurements and Formula Display

26 changes on 9 pages, taken from git (`732e79d` to `6ae9092`). Pages with an unsafe finding come first. Only the sentences that changed are shown; […] marks text left out. Tick a page once you have checked it.

**Why** lists the findings logged for the page in [model-review.md](../model-review.md), all sessions included.

## Power-Up & Reset

- [ ] Checked · [`content/docs/embedded/embedded-reality/power-up-and-reset.md`](../../content/docs/embedded/embedded-reality/power-up-and-reset.md)

**Why**

- **Wrong:** "The delay after power-on reset is a few to tens of microseconds" → 0.5–3 ms on the STM32F4 and 1–4.5 ms on the F1 *([STM32F407](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf) and [STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf) datasheets)*
- **Misleading:** "The usual power-up order is VDD, then VDDIO, then VDDA" → It varies. The STM32F0 needs VDDA first, and never below VDD *([STM32F051 datasheet](https://www.st.com/resource/en/datasheet/stm32f051c8.pdf))*
- **Misleading:** First-person claims of measurements that were not made: a USB cable shifting an antenna, supply ramps and startup times, and interrupt jitter
- **Imprecise:** "Reset threshold hysteresis is 100–200 mV" → 40 mV for power-on reset and 100 mV for brownout on STM32 *([STM32F407 datasheet](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf))*

### 1. Supply Voltage Ramp and Stability

**Before**

> I have been surprised by how often the measured ramp differs from what the schematic implies.

**After**

> The measured ramp can differ from what the schematic implies.

### 2. Startup Races

**Before**

> The datasheet for each external device specifies its power-up time, but I have found these numbers are sometimes optimistic -- adding a margin of 20-50% is cheap insurance.

**After**

> The datasheet for each external device specifies its power-up time, but that figure may be typical rather than worst case -- adding a margin of 20-50% is cheap insurance.

## Cortex-M Interrupts and the NVIC

- [ ] Checked · [`content/docs/embedded/firmware-structure/cortex-m-interrupts.md`](../../content/docs/embedded/firmware-structure/cortex-m-interrupts.md)

**Why**

- **Wrong:** "Load-multiple and divide instructions hold up an interrupt" → On M3 the processor interrupts or abandons them, to keep latency low *([Arm Cortex-M3 reference manual](https://documentation-service.arm.com/static/5e8e107f88295d1e18d34714))*
- **Misleading:** "Priority has 3 or 4 bits, with grouping, and latency is 12 cycles" → True for M3 and M4. M0 and M0+ have four levels, no grouping, and take 15–16 cycles *([Arm Cortex-M0+ user guide](https://documentation-service.arm.com/static/5f04abc8dbdee951c1cdc9f7); [Wikipedia, ARM Cortex-M](https://en.wikipedia.org/wiki/ARM_Cortex-M))*
- **Misleading:** First-person claims of measurements that were not made: a USB cable shifting an antenna, supply ramps and startup times, and interrupt jitter

### 1. Jitter

**Before**

> I have found that jitter is often a bigger problem in practice than absolute latency — a system with 2 µs average latency and 10 µs jitter is harder to work with than one with 5 µs average and 0.5 µs jitter.

**After**

> Jitter can be a bigger problem in practice than absolute latency — a system with 2 µs average latency and 10 µs jitter is harder to work with than one with 5 µs average and 0.5 µs jitter.

## Ground Planes & Counterpoise

- [ ] Checked · [`content/docs/radio-rf/antennas/ground-planes-and-counterpoise.md`](../../content/docs/radio-rf/antennas/ground-planes-and-counterpoise.md)

**Why**

- **Wrong:** "40 × 30 mm is about a credit card; losing 3–6 dB is half to a quarter of the power" → A card is 85 × 54 mm. 3–6 dB is half to three quarters lost *(Calculated)*
- **Misleading:** First-person claims of measurements that were not made: a USB cable shifting an antenna, supply ramps and startup times, and interrupt jitter

### 1. Why Moving a Ground Wire Changes Antenna Performance

**Before**

> I've seen cases where moving a USB cable 2 cm shifted a 2.4 GHz antenna's resonance by 50 MHz and degraded the match from VSWR 1.3:1 to 3:1.

**After**

> Moving a USB cable by a couple of centimeters can shift the resonance of a 2.4 GHz antenna by tens of MHz and noticeably degrade the match.

## Antenna Tuning Experiments

- [ ] Checked · [`content/docs/radio-rf/practical-rf-projects/antenna-tuning-experiments.md`](../../content/docs/radio-rf/practical-rf-projects/antenna-tuning-experiments.md)

**Why**

- **Wrong:** "The dipole resonates at 152 MHz until trimmed" → Trimming raises the frequency, so it starts low, at 139.5 MHz as in the page's own table *(Reasoning)*
- **Wrong:** "A 73 Ω dipole shows over 20 dB return loss; 38 + j5 Ω shows 11" → 14.6 and 16.6 dB. Several other values did not match their impedances *(Calculated)*
- **Wrong:** "Impedance peaks at half a wavelength above ground" → At about a third of a wavelength, near 98 Ω over a perfect ground *(Calculated from the image antenna)*
- **Wrong:** "25.7 cm is a 292 MHz monopole, "about half that" for 2 m" → About double: 49 cm *(Calculated)*
- **Wrong:** "A 15 cm monopole at 146 MHz is 60% of full size, −j150 Ω, tuned by 0.16 µH" → 15 cm is 30%. 60% is 31 cm, about −j270 Ω and 0.29 µH *(Calculated)*
- **Wrong:** "Trimming moves the point clockwise" → Counterclockwise. Removing inductive reactance is like lowering the frequency *(Reasoning)*
- **Wrong:** Three tables of invented results shown as real: "Experimental data", "Actual (First Build)", and a commercial antenna comparison. Confirmed on 2026-12-28 that nothing in the notebook has been measured yet. The height table is now calculated, and the other two are labeled as examples
- **Imprecise:** "Start at 53 cm per leg for 146 MHz" → That is nearly 9% long. 51 cm is 5% long and gives the 139.5 MHz in the table *(Calculated)*

### 1. Antenna Tuning Experiments

**Before**

> The theoretical half-wave dipole for 146 MHz is 97.3 cm tip to tip — but one built and hung in a garage resonates at 139 MHz until trimmed, and its impedance is 62 ohms instead of 73 because the ceiling is 2 meters away.

**After**

> The theoretical half-wave dipole for 146 MHz is 97.3 cm tip to tip — but one hung in a garage might resonate at 139 MHz until trimmed, with an impedance well away from 73 ohms because the ceiling is close.

### 2. Building a Half-Wave Dipole: Cut, Measure, Trim

**Before**

> Typical results from a first dipole build:

**After**

> The numbers below are an invented example of how a first build might go. They are not measurements:

### 3. Building a Half-Wave Dipole: Cut, Measure, Trim

**Before**

> \| Measurement \| Expected (Theory) \| Actual (First Build) \| After Trimming \|

**After**

> \| Quantity \| Expected (Theory) \| Example First Build \| Example After Trimming \|

### 4. Building a Half-Wave Dipole: Cut, Measure, Trim

**Before**

> The "actual" column reflects real-world effects:

**After**

> The example columns stand in for real-world effects:

### 5. Effect of Height Above Ground

**Before**

> Experimental data from a 146 MHz dipole at various heights above earth ground:

**After**

> Calculated values for a thin horizontal 146 MHz dipole over a perfectly conducting ground (not measurements):

### 6. Effect of Height Above Ground

**Before**

> \| Height Above Ground \| Resonant Frequency \| Impedance at Resonance \| Return Loss \|
>
> \|---\|---\|---\|---\|
>
> \| 0.5 m (0.24lambda) \| 148.2 MHz \| 38 + j5 ohm \| 17 dB \|
>
> \| 1.0 m (0.49lambda) \| 145.1 MHz \| 72 - j8 ohm \| 14 dB \|
>
> \| 1.5 m (0.73lambda) \| 146.3 MHz \| 56 + j2 ohm \| 25 dB \|
>
> \| 2.0 m (0.97lambda) \| 145.8 MHz \| 68 - j4 ohm \| 16 dB \|
>
> \| 3.0 m (1.46lambda) \| 146.0 MHz \| 70 + j1 ohm \| 16 dB \|

**After**

> \| Height Above Ground \| Feedpoint Resistance \| VSWR in a 50 ohm System \|
>
> \|---\|---\|---\|
>
> \| 0.25 m (0.12lambda) \| 31 ohm \| 1.6:1 \|
>
> \| 0.5 m (0.24lambda) \| 84 ohm \| 1.7:1 \|
>
> \| 0.68 m (0.33lambda) \| 98 ohm \| 2.0:1 \|
>
> \| 1.0 m (0.49lambda) \| 72 ohm \| 1.4:1 \|
>
> \| 2.0 m (0.97lambda) \| 75 ohm \| 1.5:1 \|
>
> \| 3.0 m (1.46lambda) \| 76 ohm \| 1.5:1 \|

### 7. Effect of Height Above Ground

**Before**

> The pattern shows significant variation at low heights, converging toward the free-space values as height increases. For comparison, theory for a horizontal dipole over a perfect ground gives a peak of about 98 ohms at a third of a wavelength, close to 73 ohms again at half a wavelength, and about 80 ohms at a quarter wavelength, falling quickly below that. Real earth softens the swing, and in the lowest row it does not match the measurement, so other objects probably played a part.

**After**

> The VSWR column assumes the antenna is re-trimmed to resonance at each height, because the ground also shifts the resonant frequency. The resistance swings widely at low heights and settles toward the free-space 73 ohms as height increases. Real earth softens the swing, and nearby objects add effects of their own, so a real antenna will not follow this table exactly. Measuring one at several heights and comparing it with the table would be a good experiment.

### 8. Effect of Height Above Ground

**Before**

> The same antenna went from 1.1:1 at 1.5 meters to 1.5:1 at 1 meter in the table above.

**After**

> In the table above, the same antenna goes from 1.4:1 at 1 meter to 2.0:1 at 0.68 meters.

### 9. Comparing Commercial Antenna vs Homebrew

**Before**

> Typical comparison results at 146 MHz:

**After**

> The kind of result to expect at 146 MHz (invented example values, not measurements):

## Enclosure Effects on RF Systems

- [ ] Checked · [`content/docs/radio-rf/practical-rf-projects/enclosure-effects-on-rf.md`](../../content/docs/radio-rf/practical-rf-projects/enclosure-effects-on-rf.md)

**Why**

- **Wrong:** "The lowest cavity mode is where the longest side is half a wavelength; 1.6 and 2.7 GHz" → It depends on the two longest sides. 1.8 and 2.9 GHz by the formula on the page *(Calculated)*
- **Misleading:** "A 1 mm gap leaks at GHz" → The length of the gap matters, not its width *(Reasoning)*
- **Misleading:** Invented before and after figures shown as measurements, and advice "based on accumulated experience"

### 1. Measuring Before and After

**Before**

> Typical before/after measurements for a 915 MHz antenna in an ABS enclosure:

**After**

> An invented example for a 915 MHz antenna in an ABS enclosure, to show the pattern to look for. These are not measurements:

### 2. Measuring Before and After

**Before**

> The enclosure shifted the resonant frequency by 37 MHz — a 4% shift. After re-tuning (shortening the antenna element to compensate), the performance was nearly recovered, though the bandwidth was slightly reduced.

**After**

> In this example the enclosure shifts the resonant frequency by 37 MHz — a 4% shift. After re-tuning (shortening the antenna element to compensate), the performance nearly recovers, though the bandwidth is slightly reduced.

### 3. Practical Enclosure Design Advice

**Before**

> Based on accumulated experience with enclosures at RF:

**After**

> Rules of thumb for enclosures at RF:

## RF Mistakes & Postmortems

- [ ] Checked · [`content/docs/radio-rf/practical-rf-projects/rf-mistakes-and-postmortems.md`](../../content/docs/radio-rf/practical-rf-projects/rf-mistakes-and-postmortems.md)

**Why**

- **Wrong:** "10 cm of trace is 10 nH" → About 30 nH over a close plane, up to 100 without one *(Calculated)*
- **Wrong:** "A 30 mm slot is close to a 62.5 mm half wave" → It is half of that. FR4 on the slot shortens the half wave to roughly 38 mm, which is why 30 mm still radiates *(Calculated)*
- **Wrong:** Six invented failures, with measured values, introduced as "not hypothetical scenarios"
- **Misleading:** "A 300 MHz transistor "still had 6–8 dB" at 430 MHz" → Current gain is below 1 above fT. Power gain can last a little longer *(Reasoning)*

### 1. RF Mistakes & Postmortems

**Before**

> The circuits described here all started with reasonable schematics and good intentions, but each one failed in a way that revealed something important about RF behavior. These are not hypothetical scenarios — they are the kinds of failures that happen on real benches, and each one leaves the builder better equipped for the next project.

**After**

> The circuits described here are worked examples, not records of real builds: each starts with a reasonable schematic and fails in a way that reveals something important about RF behavior. The failure modes are common ones, but the frequencies, levels, and other figures are invented to make each story concrete.

## SDR-Based Experiments

- [ ] Checked · [`content/docs/radio-rf/practical-rf-projects/sdr-based-experiments.md`](../../content/docs/radio-rf/practical-rf-projects/sdr-based-experiments.md)

**Why**

- **Wrong:** "Receive NOAA APT images" → Shut down in 2025 *([NOAA](https://ospo.noaa.gov/operations/poes/status.html), [Wikipedia, APT](https://en.wikipedia.org/wiki/Automatic_picture_transmission))*
- **Wrong:** "A 14-bit Airspy" → 12-bit *([Airspy R2](https://airspy.com/airspy-r2/))*
- **Misleading:** Describe their pages as "actual RF builds", "real before-and-after data", and "discovered through experiments"
- **Imprecise:** "Dropped samples show as vertical gaps; US FM uses even channels" → Horizontal, since time runs down the waterfall. US stations use odd tenths *(Reasoning)*

### 1. SDR Limitations to Expect

**Before**

> ## SDR Limitations Discovered Through Experiments

**After**

> ## SDR Limitations to Expect

## Practical RF Projects & Case Studies

- [ ] Checked · [`content/docs/radio-rf/practical-rf-projects/_index.md`](../../content/docs/radio-rf/practical-rf-projects/_index.md)

**Why**

- **Misleading:** Describe their pages as "actual RF builds", "real before-and-after data", and "discovered through experiments"

### 1. Practical RF Projects & Case Studies

**Before**

> This section collects practical projects, experiments, and postmortems from actual RF builds — the mistakes, the surprises, and the lessons that only come from hands-on experience.

**After**

> This section collects practical projects, experiments to try, and example postmortems — the mistakes and surprises to expect. None of it is measured data yet. The figures are typical, calculated, or invented examples.

### 2. What This Section Covers

**Before**

> - **[Antenna Tuning Experiments]({{< relref "antenna-tuning-experiments" >}})** — Hands-on antenna building, measurement, and tuning with real before-and-after data.

**After**

> - **[Antenna Tuning Experiments]({{< relref "antenna-tuning-experiments" >}})** — Hands-on antenna building, measurement, and tuning, with example and calculated values.

### 3. What This Section Covers

**Before**

> - **[RF Mistakes & Postmortems]({{< relref "rf-mistakes-and-postmortems" >}})** — Detailed accounts of RF failures and the lessons extracted from each one.

**After**

> - **[RF Mistakes & Postmortems]({{< relref "rf-mistakes-and-postmortems" >}})** — Worked examples of RF failures and the lessons to take from each one.

### 4. What This Section Covers

**Before**

> - **[Enclosure Effects on RF Systems]({{< relref "enclosure-effects-on-rf" >}})** — How metal and plastic enclosures change RF behavior, with measurement data and practical advice.

**After**

> - **[Enclosure Effects on RF Systems]({{< relref "enclosure-effects-on-rf" >}})** — How metal and plastic enclosures change RF behavior, with example figures and practical advice.

### 5. What This Section Covers

**Before**

> - **[Lessons Learned from Real Builds]({{< relref "lessons-learned" >}})** — Distilled wisdom from hands-on RF work: habits, principles, and hard-won rules of thumb.

**After**

> - **[Lessons for Real Builds]({{< relref "lessons-learned" >}})** — Habits, principles, and rules of thumb to have ready before building.

## Lessons for Real Builds

- [ ] Checked · [`content/docs/radio-rf/practical-rf-projects/lessons-learned.md`](../../content/docs/radio-rf/practical-rf-projects/lessons-learned.md)

**Why**

- **Misleading:** Says that every rule comes "from real builds and real frustrations". Title changed from *Lessons Learned from Real Builds*

### 1. 

**Before**

> "Lessons Learned from Real Builds"

**After**

> "Lessons for Real Builds"

### 2. Lessons for Real Builds

**Before**

> # Lessons Learned from Real Builds

**After**

> # Lessons for Real Builds

### 3. Lessons for Real Builds

**Before**

> Every rule of thumb in this section was learned the hard way — through failed circuits, wasted debugging hours, and the slow realization that RF design rewards discipline and punishes shortcuts. These lessons are not theoretical; they come from real builds and real frustrations, distilled into principles worth remembering.

**After**

> RF design rewards discipline and punishes shortcuts. The rules of thumb here are common RF practice, collected to have ready before building. They have not been checked by measurement here yet, and the numbers in them are examples.
