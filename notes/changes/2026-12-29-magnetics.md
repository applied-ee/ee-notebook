# Magnetics gaps

41 changes on 13 pages, taken from git (`27fd3e9` to `a195569`). Pages with an unsafe finding come first. Only the sentences that changed are shown; […] marks text left out. Tick a page once you have checked it.

**Why** lists the findings logged for the page in [model-review.md](../model-review.md), all sessions included.

## Switching Regulators

- [ ] Checked · [`content/docs/analog/power-and-regulation/switching-regulators.md`](../../content/docs/analog/power-and-regulation/switching-regulators.md)

**Why**

- **Unsafe:** "Boost section has no mention of short circuits" → Most have a direct path from input to output through the inductor and diode: turning the converter off does not turn the output off, and it cannot stop a short *([TI TPS61023](https://www.ti.com/lit/ds/symlink/tps61023.pdf) lists true disconnection as a special feature; Reasoning)*
- **Wrong:** "The loop to keep tight runs through the inductor. Said twice" → The critical loop is input capacitor, switch, diode, and back. The inductor is not in it. In a boost it is switch, diode, output capacitor *([Rohm, converter PCB layout](https://fscdn.rohm.com/en/products/databook/applinote/ic/power/switching_regulator/converter_pcb_layout_appli-e.pdf))*
- **Wrong:** "12 V to 3.3 V at 1 A: 0.5–1.5 W lost at 85–95%, 6–17× less heat" → 0.17–0.58 W at those efficiencies, 15–50× less *(Calculated)*
- **Misleading:** "A boost converter cannot regulate at light load" → Many skip pulses and can. Later the page says "some" *([TI TPS61023](https://www.ti.com/lit/ds/symlink/tps61023.pdf))*
- **Misleading:** "An LDO with a few hundred mV of headroom cleans up switching noise" → Rejection falls near dropout and is weak at switching frequencies. *Linear Regulators* says so *([TI TLV700](https://www.ti.com/lit/ds/symlink/tlv700.pdf))*
- **Misleading:** "Audible whine is inductor magnetostriction" → Ceramic capacitors are as common a cause *(*Audible Noise*)*

### 1. Core Topologies

**Before**

> *(nothing)*

**After**

> The duty cycle formulas below all come from one rule: in steady state, the inductor's average voltage is zero. [Volt-Second Balance]({{< relref "/docs/fundamentals/magnetics-in-practice/volt-second-balance" >}}) derives them. They assume that the inductor current never falls to zero.

### 2. Buck-Boost and Inverting Topologies

**Before**

> *(nothing)*

**After**

> - **Resonant (LLC):** Shapes the current with an LC tank so that the transistors switch with almost no voltage across them. Common in efficient mains supplies. See [Resonant Energy Transfer]({{< relref "/docs/fundamentals/magnetics-in-practice/resonant-energy-transfer" >}})

## Transformers

- [ ] Checked · [`content/docs/fundamentals/passive-components/transformers.md`](../../content/docs/fundamentals/passive-components/transformers.md)

**Why**

- **Unsafe:** "Output too high from a CT: "check the burden resistor immediately"" → Sends the reader to a terminal that may be at kilovolts. The primary must be off first *(Reasoning)*
- **Unsafe:** "A 1500 V rating withstands that voltage between windings" → It is a test, usually for 60 seconds. For 1500 V the working voltage is about 220–250 V *([Coilcraft](https://www.coilcraft.com/getmedia/0a2a7ef0-3fd8-4823-a32e-92df227208b9/Doc1226_Hipot_Testing.pdf))*
- **Unsafe:** "Isolation is a property of transformers: "no DC path"" → Not autotransformers, including variacs, which share one winding *(*Variac*)*
- **Misleading:** "Leakage is why flyback transformers have a gapped core" → The gap is there to store energy. It does not reduce leakage *(Reasoning)*

### 1. Magnetizing Inductance

**Before**

> - Determines the minimum operating frequency. Below it, the core saturates on each cycle

**After**

> - Rises as turns squared, and falls if the core has a gap: L_m = μ₀ × μ_r × N² × A_e / l_e
>
> A calculated example is a 120 V, 60 Hz primary of 300 turns, on a core with a 10 cm² cross-section, a 25 cm path, and an effective permeability of 4,000:
>
> - L_m ≈ 1.8 H
>
> - Magnetizing current ≈ 120 V / (2π × 60 Hz × 1.8 H) ≈ 0.18 A RMS
>
> - That is about 21 VA with no load connected, but very little of it is real power, because the current lags the voltage by nearly 90°
>
> In a real transformer the current is not a sine wave. It has sharp peaks, where the core approaches saturation at the top of each flux swing.
>
> **Magnetizing current sets the core flux, and load current does not.** Load current in the secondary is matched by extra current in the primary, and their flux cancels. So an overloaded transformer overheats, but doesn't saturate. Its flux limit comes from voltage, frequency, turns, and core area, which also set the minimum operating frequency. See [Volt-Second Balance]({{< relref "../magnetics-in-practice/volt-second-balance" >}}).

## 📖 Glossary

- [ ] Checked · [`content/docs/glossary.md`](../../content/docs/glossary.md)

**Why**

- **Unsafe:** Isolation transformer: same omission, that a scope clip earths the circuit again

### 1. B

**Before**

> *(nothing)*

**After**

> <a id="b-h-loop"></a>
>
> **B-H loop** — A plot of flux density against field strength in a magnetic material. Its flat top is saturation, and its area is the energy lost in each cycle. See [Flux, Reluctance & the B-H Loop]({{< relref "/docs/fundamentals/magnetics-in-practice/flux-and-the-bh-loop" >}}).

### 2. C

**Before**

> *(nothing)*

**After**

> <a id="coercivity"></a>
>
> **Coercivity** — The reverse magnetic field needed to bring the flux in a magnetized material back to zero. See [Flux, Reluctance & the B-H Loop]({{< relref "/docs/fundamentals/magnetics-in-practice/flux-and-the-bh-loop" >}}).

### 3. C

**Before**

> *(nothing)*

**After**

> <a id="core-reset"></a>
>
> **Core reset** — Returning a transformer core to its starting flux before the next pulse, so that flux does not build up. See [Volt-Second Balance]({{< relref "/docs/fundamentals/magnetics-in-practice/volt-second-balance" >}}).

### 4. C

**Before**

> *(nothing)*

**After**

> <a id="coupled-inductor"></a>
>
> **Coupled inductor** — Two or more windings that share flux and are meant to store energy. A flyback transformer is one. See [Inductors]({{< relref "/docs/fundamentals/passive-components/inductors" >}}).

### 5. F

**Before**

> *(nothing)*

**After**

> <a id="flux-density"></a>
>
> **Flux density** — Magnetic flux per unit area, measured in tesla. Core materials saturate at a certain flux density. See [Flux, Reluctance & the B-H Loop]({{< relref "/docs/fundamentals/magnetics-in-practice/flux-and-the-bh-loop" >}}).

### 6. F

**Before**

> *(nothing)*

**After**

> <a id="flux-walking"></a>
>
> **Flux walking** — A drift of core flux toward saturation, caused by slightly unequal volt-seconds in the two halves of a push-pull or bridge converter. See [Volt-Second Balance]({{< relref "/docs/fundamentals/magnetics-in-practice/volt-second-balance" >}}).

### 7. L

**Before**

> *(nothing)*

**After**

> <a id="leakage-inductance"></a>
>
> **Leakage inductance** — Inductance from flux that does not link both windings of a transformer. It causes voltage spikes and ringing when current is interrupted. See [Leakage, Stray Capacitance & Ringing]({{< relref "/docs/fundamentals/magnetics-in-practice/leakage-and-ringing" >}}).
>
> <a id="llc-converter"></a>
>
> **LLC converter** — A resonant converter that uses two inductances and a capacitor to switch its transistors at almost zero voltage. Frequency controls the output. See [Resonant Energy Transfer]({{< relref "/docs/fundamentals/magnetics-in-practice/resonant-energy-transfer" >}}).

### 8. M

**Before**

> *(nothing)*

**After**

> <a id="magnetizing-inductance"></a>
>
> **Magnetizing inductance** — The inductance of a transformer winding with no load connected. Its current creates the core flux. See [Transformers]({{< relref "/docs/fundamentals/passive-components/transformers" >}}).

### 9. R

**Before**

> *(nothing)*

**After**

> <a id="reluctance"></a>
>
> **Reluctance** — Opposition to magnetic flux along a path. An air gap has far more than the same length of core. See [Flux, Reluctance & the B-H Loop]({{< relref "/docs/fundamentals/magnetics-in-practice/flux-and-the-bh-loop" >}}).
>
> <a id="remanence"></a>
>
> **Remanence** — The flux density left in a magnetic material when the current returns to zero. See [Flux, Reluctance & the B-H Loop]({{< relref "/docs/fundamentals/magnetics-in-practice/flux-and-the-bh-loop" >}}).

### 10. V

**Before**

> *(nothing)*

**After**

> <a id="volt-second-balance"></a>
>
> **Volt-second balance** — The rule that an ideal inductor has zero average voltage in steady state. It gives the duty cycle of a switching converter. See [Volt-Second Balance]({{< relref "/docs/fundamentals/magnetics-in-practice/volt-second-balance" >}}).

### 11. Z

**Before**

> *(nothing)*

**After**

> <a id="zero-voltage-switching"></a>
>
> **Zero-voltage switching** — Turning a transistor on when there is almost no voltage across it, so that little energy is lost. See [Resonant Energy Transfer]({{< relref "/docs/fundamentals/magnetics-in-practice/resonant-energy-transfer" >}}).

## Formula Reference

- [ ] Checked · [`content/docs/appendix/formulas.md`](../../content/docs/appendix/formulas.md)

**Why**

- **Wrong:** "20 kHz audio at 16-bit quality needs under 1 ns of jitter" → 1 ns gives 78 dB. For 96 dB it takes about 130 ps *(Calculated)*
- **Wrong:** "Dipole length 142.5/f is "for each arm"" → That is the whole antenna. Each arm is half, 71.25/f. An antenna cut this way resonates at half the frequency *(Calculated)*
- **Wrong:** A synchronizer at 1 GHz may last only months. That takes about 0.3 ns to resolve, not the 1 ns period
- **Wrong:** Inline math showed as raw text in 71 places, and one display formula was broken. Hugo removed the backslashes before KaTeX ran. Fixed for the whole site in `hugo.toml`, which also restores percent signs in formulas on four audio pages
- **Misleading:** "Matching for maximum power is important in audio" → Same as on *Thévenin & Norton* *(*Thévenin & Norton*)*
- **Misleading:** Even harmonics warm, odd ones harsh. Same as on *Measurement & Perception*
- **Imprecise:** "Effective aperture is "larger than physical size at low frequencies, which is why" dishes must be larger" → The two halves do not follow. For a fixed gain, aperture grows with wavelength squared, so the dish must *(Reasoning)*

### 1. Magnetics

**Before**

> *(nothing)*

**After**

> **Volt-seconds and flux**
>
> $$\int V\,dt = L\,\Delta I = N A_e\,\Delta B$$
>
> Voltage times time sets the change in current and flux. Over one steady-state cycle, it adds up to zero for an ideal inductor.
>
> **Transformer peak flux density (sine wave)**
>
> $$B_{peak} = \frac{V_{rms}}{4.44\,f\,N\,A_e}$$
>
> Load current does not appear. Too much voltage or too low a frequency saturates the core.
>
> **Reluctance and inductance**
>
> $$\mathcal{R} = \frac{l}{\mu_0 \mu_r A} \qquad L = \frac{N^2}{\mathcal{R}}$$
>
> Reluctances in series add, so a short air gap can dominate a long core.
>
> **Mutual inductance**
>
> $$M = k\sqrt{L_1 L_2}$$
>
> Two coupled coils in series measure \(L_1 + L_2 \pm 2M\).
>
> **Resonant tank characteristic impedance**
>
> $$Z_0 = \sqrt{\frac{L}{C}}$$
>
> Peak voltage divided by peak current when energy swaps between \(L\) and \(C\).

## Resonance & Q Factor

- [ ] Checked · [`content/docs/fundamentals/ac-impedance/resonance-and-q.md`](../../content/docs/fundamentals/ac-impedance/resonance-and-q.md)

**Why**

- **Wrong:** "Q below 1 is overdamped, and Q of 0.5 to 1 is critically damped to underdamped" → The two ranges overlap. Overdamped is below 0.5, and critical damping is exactly 0.5 *(Calculation)*
- **Wrong:** "Quartz crystals have a Q of 100 to 1000+" → 10,000 to over 100,000, as the same page says further down *(The page itself)*
- **Misleading:** "A small resistor in series with L, "or parallel with a capacitor", damps ringing" → A small resistor across the capacitor shorts out the DC. It needs to be near √(L/C), with a blocking capacitor in series *(Reasoning)*
- **Misleading:** "Crystals run at one resonance or the other, chosen by "series vs. parallel cut"" → Most below 30 MHz run between the two, set by the load capacitance. The cut (AT, for example) is something else *([Wikipedia, crystal oscillator](https://en.wikipedia.org/wiki/Crystal_oscillator))*

### 1. Intentional Resonance

**Before**

> *(nothing)*

**After**

> Power electronics also uses it on purpose, for soft switching and wireless power. See [Resonant Energy Transfer]({{< relref "/docs/fundamentals/magnetics-in-practice/resonant-energy-transfer" >}}).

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

> Power is reapplied at a voltage zero-crossing — this means the voltage integral (which determines flux) drives the core through a full half-cycle swing from the residual point.

**After**

> Power is reapplied at a voltage zero-crossing — this means the voltage integral (the [volt-seconds]({{< relref "volt-second-balance" >}}), which determine flux) drives the core through a full half-cycle swing from the residual point.

## Saturation in Practice

- [ ] Checked · [`content/docs/fundamentals/magnetics-in-practice/saturation.md`](../../content/docs/fundamentals/magnetics-in-practice/saturation.md)

**Why**

- **Wrong:** "Laminated steel saturates at 1.0–1.5 T" → 1.6–2.2 T for transformer steel *([Wikipedia, saturation](https://en.wikipedia.org/wiki/Saturation_(magnetic)))*
- **Misleading:** "A core stores energy by aligning its domains" → In a gapped core, most of the energy is in the gap, as *Selection Guide* says *(Calculation: 93% in a 0.5 mm gap)*
- **Misleading:** "Saturation depends on current" → True for inductors. Volts and time set a transformer's flux, and load current does not *(Transformer EMF equation, as on *Transformers*)*

### 1. What Saturation Actually Is

**Before**

> A magnetic core stores energy by aligning magnetic domains in the core material. As current through the winding increases, more domains align with the applied field. When most of the domains are aligned, the core can't store more flux — it's saturated.

**After**

> A magnetic core carries flux by aligning magnetic domains in the core material. As the applied field increases, more domains align with it. When most of the domains are aligned, more field adds almost no more flux — the core is saturated. The [B-H loop]({{< relref "flux-and-the-bh-loop" >}}) shows this as a flat top. (In a gapped core, most of the *energy* is stored in the gap, not in the core.)

### 2. What Saturation Actually Is

**Before**

> Saturation occurs when B reaches the material's B_sat — typically 300–500 mT for ferrites about 1.0–1.5 T for powdered iron, and 1.6–2.2 T for laminated transformer steel.

**After**

> Saturation occurs when B reaches the material's B_sat — typically 300–500 mT for ferrites, about 1.0–1.5 T for powdered iron, and 1.6–2.2 T for laminated transformer steel.

### 3. Why It's Current-Dependent

**Before**

> Saturation depends on flux density, which depends on current. This makes inductor behavior nonlinear in a way that resistors and capacitors aren't:

**After**

> This applies to inductors, including flyback transformers, where the circuit sets the current. An ordinary transformer is different: applied voltage and time set its flux, and load current does not saturate it. See [Volt-Second Balance]({{< relref "volt-second-balance" >}}).
>
> In an inductor, saturation depends on flux density, which depends on current. This makes inductor behavior nonlinear in a way that resistors and capacitors aren't:

### 4. Caveats

**Before**

> This is called "flux walking" and is a common failure mode in full-bridge and push-pull converters

**After**

> This is called ["flux walking"]({{< relref "volt-second-balance" >}}) and is a common failure mode in full-bridge and push-pull converters

## Magnetics in Practice

- [ ] Checked · [`content/docs/fundamentals/magnetics-in-practice/_index.md`](../../content/docs/fundamentals/magnetics-in-practice/_index.md)

### 1. What This Section Covers

**Before**

> *(nothing)*

**After**

> - **[Flux, Reluctance & the B-H Loop]({{< relref "flux-and-the-bh-loop" >}})** — What flux is, why an air gap stores energy, and what the B-H loop says about a core.
>
> - **[Volt-Second Balance]({{< relref "volt-second-balance" >}})** — How voltage and time set the flux, where converter duty cycles come from, core reset, and flux walking.

### 2. What This Section Covers

**Before**

> *(nothing)*

**After**

> - **[Resonant Energy Transfer]({{< relref "resonant-energy-transfer" >}})** — Swapping energy between L and C on purpose: soft switching, LLC converters, and wireless power.

## Flux, Reluctance & the B-H Loop

- [ ] Checked · [`content/docs/fundamentals/magnetics-in-practice/flux-and-the-bh-loop.md`](../../content/docs/fundamentals/magnetics-in-practice/flux-and-the-bh-loop.md)

### 1. 

**Before**

> *(nothing)*

**After**

> ---
>
> title: "Flux, Reluctance & the B-H Loop"
>
> weight: 4
>
> ---
>
> {{< katex >}}{{< /katex >}}
>
> # Flux, Reluctance & the B-H Loop
>
> Current in a coil magnetizes the core. Flux is the result. Almost everything else in this section, from saturation to core loss to inrush, is a statement about how much flux there is and how the core material responds to it.
>
> ## The Four Quantities
>
> \| Quantity \| Symbol \| Unit \| What it describes \|
>
> \|---\|---\|---\|---\|
>
> \| Magnetomotive force \| \(NI\) \| ampere-turns \| The push: turns times current \|
>
> \| Field strength \| \(H\) \| A/m \| The push per meter of magnetic path \|
>
> \| Flux density \| \(B\) \| tesla (T) \| The response at one place in the core \|
>
> \| Flux \| \(\Phi\) \| weber (Wb) \| The total through the whole cross-section \|
>
> They connect in a chain. For a core with path length \(l_e\) and cross-section \(A_e\):
>
> $$H = \frac{NI}{l_e} \qquad B = \mu_0 \mu_r H$$
>
> $$\Phi = B A_e$$
>
> Permeability, \(\mu_r\), is how much more flux the material gives than air for the same push. Power ferrite is around 2,000. Air is 1.
>
> **The core material limits B, not flux or current.** That is why saturation is quoted in tesla, and why a bigger cross-section carries more flux before it saturates.
>
> ## Two Ways to Look at Flux
>
> The same flux can be worked out from either side of the winding:
>
> $$N\Phi = L I \qquad\qquad V = N\frac{d\Phi}{dt}$$
>
> The first starts from current, and suits an inductor, where the circuit sets the current. The second is Faraday's law. It starts from voltage and time, and suits a transformer, where the circuit sets the voltage. Both are always true. [Volt-Second Balance]({{< relref "volt-second-balance" >}}) follows the second one.
>
> ## Reluctance: Ohm's Law for Flux
>
> Reluctance is how hard it is to push flux along a path:
>
> $$\mathcal{R} = \frac{l}{\mu_0 \mu_r A} \qquad \Phi = \frac{NI}{\mathcal{R}}$$
>
> $$L = \frac{N^2}{\mathcal{R}}$$
>
> Ampere-turns act like voltage, flux like current, and reluctance like resistance. Reluctances in series add. The comparison has one limit: a resistor turns energy into heat, but reluctance does not. A gap *stores* energy.
>
> Because permeability is in the denominator, a very short air gap can outweigh a long core. Half a millimeter of air is as hard to cross as one meter of ferrite with \(\mu_r\) = 2,000.
>
> ## Why a Gap Stores More Energy
>
> This is the part that seems backwards. Adding a gap *lowers* the inductance, yet the part can store far more energy.
>
> A calculated example uses a ferrite core with \(A_e\) = 100 mm², \(l_e\) = 70 mm, \(\mu_r\) = 2,000, and 20 turns, held to 0.3 T:
>
> \| \| No gap \| 0.5 mm gap \|
>
> \|---\|---\|---\|
>
> \| Reluctance \| 0.279 × 10⁶ A/Wb \| 4.26 × 10⁶ A/Wb \|
>
> \| Inductance \| 1,436 µH \| 94 µH \|
>
> \| Current at 0.3 T \| 0.42 A \| 6.4 A \|
>
> \| Energy at 0.3 T, ½LI² \| 0.13 mJ \| 1.9 mJ \|
>
> Inductance falls by a factor of 15, but the current allowed rises by 15. Energy depends on current squared, so it also rises by 15.
>
> The energy is mostly in the air. Energy per volume is
>
> $$\frac{B^2}{2\mu_0\mu_r}$$
>
> and \(B\) is about the same in the gap as in the core. The gap's low permeability therefore gives it 2,000 times the energy density. In this example the gap is under 1% of the volume and holds 93% of the energy.
>
> The gap also steadies the inductance. If the ferrite's permeability falls by 25%, the ungapped inductance falls by 25%, but the gapped inductance falls by only about 2%.
>
> The figures ignore fringing, where flux bulges out around the gap. Fringing makes the real inductance somewhat higher than this.
>
> ## The B-H Loop
>
> {{< circuit caption="Left: a B-H loop. Right: the same material with and without an air gap (its width left out). The gap tilts the curve, so more ampere-turns are needed to reach the same flux density. Sketches, not a real material." >}}
>
> <svg viewBox="0 0 610 255" width="610" height="255" role="img" aria-label="Two plots of flux density against magnetizing force" style="max-width:100%;height:auto">
>
> <style>.w{stroke:currentColor;stroke-width:2;fill:none}.t{stroke:currentColor;stroke-width:1;fill:none;opacity:.5}.d{stroke:currentColor;stroke-width:2;fill:none;stroke-dasharray:6 4}.a{fill:currentColor;opacity:.15}.l{font-family:Georgia,serif;font-size:13px;fill:currentColor}</style>
>
> <line x1="30" y1="120" x2="270" y2="120" class="t"/>
>
> <line x1="150" y1="15" x2="150" y2="225" class="t"/>
>
> <path d="M60.0,202.9 L62.2,202.6 L64.5,202.2 L66.8,201.8 L69.0,201.3 L71.2,200.8 L73.5,200.2 L75.8,199.6 L78.0,198.8 L80.2,197.9 L82.5,196.9 L84.8,195.8 L87.0,194.6 L89.2,193.1 L91.5,191.6 L93.8,189.8 L96.0,187.8 L98.2,185.5 L100.5,183.1 L102.8,180.3 L105.0,177.3 L107.2,174.0 L109.5,170.4 L111.8,166.5 L114.0,162.3 L116.2,157.7 L118.5,153.0 L120.8,147.9 L123.0,142.6 L125.2,137.1 L127.5,131.5 L129.8,125.8 L132.0,120.0 L134.2,114.2 L136.5,108.5 L138.8,102.9 L141.0,97.4 L143.2,92.1 L145.5,87.0 L147.8,82.3 L150.0,77.7 L152.2,73.5 L154.5,69.6 L156.8,66.0 L159.0,62.7 L161.2,59.7 L163.5,56.9 L165.8,54.5 L168.0,52.2 L170.2,50.2 L172.5,48.4 L174.8,46.9 L177.0,45.4 L179.2,44.2 L181.5,43.1 L183.8,42.1 L186.0,41.2 L188.2,40.4 L190.5,39.8 L192.8,39.2 L195.0,38.7 L197.2,38.2 L199.5,37.8 L201.8,37.4 L204.0,37.1 L206.2,36.9 L208.5,36.6 L210.8,36.4 L213.0,36.2 L215.2,36.1 L217.5,35.9 L219.8,35.8 L222.0,35.7 L224.2,35.6 L226.5,35.6 L228.8,35.5 L231.0,35.4 L233.2,35.4 L235.5,35.3 L237.8,35.3 L240.0,35.2" class="w"/>
>
> <path d="M60.0,204.8 L62.2,204.7 L64.5,204.7 L66.8,204.6 L69.0,204.6 L71.2,204.5 L73.5,204.4 L75.8,204.4 L78.0,204.3 L80.2,204.2 L82.5,204.1 L84.8,203.9 L87.0,203.8 L89.2,203.6 L91.5,203.4 L93.8,203.1 L96.0,202.9 L98.2,202.6 L100.5,202.2 L102.8,201.8 L105.0,201.3 L107.2,200.8 L109.5,200.2 L111.8,199.6 L114.0,198.8 L116.2,197.9 L118.5,196.9 L120.8,195.8 L123.0,194.6 L125.2,193.1 L127.5,191.6 L129.8,189.8 L132.0,187.8 L134.2,185.5 L136.5,183.1 L138.8,180.3 L141.0,177.3 L143.2,174.0 L145.5,170.4 L147.8,166.5 L150.0,162.3 L152.2,157.7 L154.5,153.0 L156.8,147.9 L159.0,142.6 L161.2,137.1 L163.5,131.5 L165.8,125.8 L168.0,120.0 L170.2,114.2 L172.5,108.5 L174.8,102.9 L177.0,97.4 L179.2,92.1 L181.5,87.0 L183.8,82.3 L186.0,77.7 L188.2,73.5 L190.5,69.6 L192.8,66.0 L195.0,62.7 L197.2,59.7 L199.5,56.9 L201.8,54.5 L204.0,52.2 L206.2,50.2 L208.5,48.4 L210.8,46.9 L213.0,45.4 L215.2,44.2 L217.5,43.1 L219.8,42.1 L222.0,41.2 L224.2,40.4 L226.5,39.8 L228.8,39.2 L231.0,38.7 L233.2,38.2 L235.5,37.8 L237.8,37.4 L240.0,37.1" class="w"/>
>
> <text x="268" y="136" class="l" text-anchor="end">H</text>
>
> <text x="158" y="24" class="l" text-anchor="start">B</text>
>
> <circle cx="150" cy="77.7" r="4" fill="currentColor"/>
>
> <text x="142" y="74" class="l" text-anchor="end">remanence</text>
>
> <circle cx="132" cy="120" r="4" fill="currentColor"/>
>
> <text x="126" y="138" class="l" text-anchor="end">coercivity</text>
>
> <text x="238" y="28" class="l" text-anchor="middle">saturation</text>
>
> <text x="150" y="245" class="l" text-anchor="middle">The loop</text>
>
> <line x1="320" y1="120" x2="590" y2="120" class="t"/>
>
> <line x1="455" y1="15" x2="455" y2="225" class="t"/>
>
> <path d="M397.8,201.9 L400.7,201.3 L403.5,200.5 L406.4,199.5 L409.2,198.3 L412.1,196.9 L415.0,195.3 L417.8,193.2 L420.7,190.9 L423.5,188.0 L426.4,184.7 L429.3,180.9 L432.1,176.4 L435.0,171.4 L437.8,165.6 L440.7,159.3 L443.6,152.3 L446.4,144.8 L449.3,136.8 L452.1,128.5 L455.0,120.0 L457.9,111.5 L460.7,103.2 L463.6,95.2 L466.4,87.7 L469.3,80.7 L472.2,74.4 L475.0,68.6 L477.9,63.6 L480.7,59.1 L483.6,55.3 L486.5,52.0 L489.3,49.1 L492.2,46.8 L495.0,44.7 L497.9,43.1 L500.8,41.7 L503.6,40.5 L506.5,39.5 L509.3,38.7 L512.2,38.1" class="w"/>
>
> <path d="M332.6,201.9 L336.0,201.3 L339.5,200.5 L343.1,199.5 L346.9,198.3 L350.9,196.9 L355.1,195.3 L359.6,193.2 L364.3,190.9 L369.4,188.0 L374.9,184.7 L380.8,180.9 L387.2,176.4 L394.1,171.4 L401.5,165.6 L409.5,159.3 L417.9,152.3 L426.7,144.8 L435.9,136.8 L445.4,128.5 L455.0,120.0 L464.6,111.5 L474.1,103.2 L483.3,95.2 L492.1,87.7 L500.5,80.7 L508.5,74.4 L515.9,68.6 L522.8,63.6 L529.2,59.1 L535.1,55.3 L540.6,52.0 L545.7,49.1 L550.4,46.8 L554.9,44.7 L559.1,43.1 L563.1,41.7 L566.9,40.5 L570.5,39.5 L574.0,38.7 L577.4,38.1" class="d"/>
>
> <text x="588" y="136" class="l" text-anchor="end">N × I</text>
>
> <text x="463" y="24" class="l" text-anchor="start">B</text>
>
> <text x="449" y="50" class="l" text-anchor="end">no gap</text>
>
> <text x="545" y="92" class="l" text-anchor="start">gapped</text>
>
> <text x="455" y="245" class="l" text-anchor="middle">What a gap does</text>
>
> </svg>
>
> {{< /circuit >}}
>
> \(B = \mu H\) is a straight line, and real cores do not follow one. The curve flattens at high field, which is saturation. It also takes a different path on the way down than on the way up. That lag is **hysteresis**, and it gives the loop its width.
>
> Three points on the loop have names:
>
> - **Saturation flux density** (\(B_{sat}\)): where more push gives almost no more flux
>
> - **Remanence** (\(B_r\)): the flux left when the current returns to zero
>
> - **Coercivity** (\(H_c\)): the reverse field needed to bring the flux back to zero
>
> The area inside the loop is energy lost as heat, per unit volume, once every cycle. A *soft* magnetic material has a narrow loop, and suits inductors and transformers. A *hard* magnetic material has a wide loop, and suits permanent magnets.
>
> For scale, the [TDK N87](https://www.tdk-electronics.tdk.com/download/528882/71e02c7b9384de1331b3f625ce4b2123/pdf-n87.pdf) power ferrite is specified at 490 mT at 25 °C and 390 mT at 100 °C, with a coercivity of 21 A/m and 13 A/m. The large drop in \(B_{sat}\) is why saturation has to be checked hot.
>
> Each point on the loop explains a problem covered elsewhere:
>
> \| Part of the loop \| What it causes \|
>
> \|---\|---\|
>
> \| The flat top \| [Saturation]({{< relref "saturation" >}}) \|
>
> \| The area inside \| [Hysteresis loss]({{< relref "winding-and-core-losses" >}}) \|
>
> \| Remanence \| [Inrush current]({{< relref "inrush-current" >}}) that varies from one switch-on to the next \|
>
> \| The curved sides \| Distortion in audio transformers \|
>
> ## Tips
>
> - **Use the inductance factor when the datasheet gives one** — inductance is \(A_L N^2\), with \(A_L\) usually in nH per turn squared. It already includes the core's gap
>
> - **Work out B from volts and time for a transformer, and from current for an inductor** — each uses the quantity the circuit actually sets
>
> - **Use the hot saturation figure** — the 100 °C value for ferrite, not the headline 25 °C one
>
> ## Caveats
>
> - **Permeability is not a constant** — it changes with flux level, temperature, frequency, and DC bias. The "initial permeability" in a datasheet applies to very small signals
>
> - **A gap does not raise the saturation flux density** — the material still saturates at the same B. The gap raises the *current* needed to get there
>
> - **A gap does not help a transformer driven by a fixed voltage** — volts, time, turns, and area set its AC flux swing, and none of those change. The gap only raises the magnetizing current, although it does help the core tolerate DC in the winding
>
> - **CGS units are still common** — 1 T is 10,000 gauss, and 1 oersted is about 79.6 A/m. Confusing them gives answers wrong by large factors
>
> ## In Practice
>
> - **Two cores that look identical but measure very different inductance** often differ only in the gap, which can be hidden in the center leg
>
> - **Inductance that changes after a core is reassembled** usually points to the gap. A speck of dirt or an uneven glue line between the halves acts as one
>
> - **A screwdriver that stays magnetized after touching a magnet** is showing remanence, and tapping or demagnetizing it moves it around its B-H loop

## Resonant Energy Transfer

- [ ] Checked · [`content/docs/fundamentals/magnetics-in-practice/resonant-energy-transfer.md`](../../content/docs/fundamentals/magnetics-in-practice/resonant-energy-transfer.md)

### 1. 

**Before**

> *(nothing)*

**After**

> ---
>
> title: "Resonant Energy Transfer"
>
> weight: 35
>
> ---
>
> {{< katex >}}{{< /katex >}}
>
> # Resonant Energy Transfer
>
> An inductor and a capacitor can pass the same energy back and forth many times, and lose only a little each time. In [Leakage, Stray Capacitance & Ringing]({{< relref "leakage-and-ringing" >}}) that is a nuisance to damp. Here it is put to work: to switch transistors with very little loss, and to send power across an air gap.
>
> ## The Energy Swap
>
> {{< circuit caption="Energy in an LC tank ringing down with Q = 10, over two cycles. Solid: capacitor. Dashed: inductor. Thin: the total. Calculated." >}}
>
> <svg viewBox="0 0 530 235" width="530" height="235" role="img" aria-label="Energy swapping between a capacitor and an inductor while the total falls" style="max-width:100%;height:auto">
>
> <style>.w{stroke:currentColor;stroke-width:2;fill:none}.t{stroke:currentColor;stroke-width:1;fill:none;opacity:.5}.d{stroke:currentColor;stroke-width:2;fill:none;stroke-dasharray:6 4}.a{fill:currentColor;opacity:.15}.l{font-family:Georgia,serif;font-size:13px;fill:currentColor}</style>
>
> <line x1="60" y1="190" x2="505" y2="190" class="t"/>
>
> <line x1="60" y1="25" x2="60" y2="190" class="t"/>
>
> <path d="M60.0,30.0 L61.5,30.3 L62.9,31.1 L64.4,32.5 L65.9,34.4 L67.3,36.9 L68.8,39.8 L70.3,43.2 L71.7,47.1 L73.2,51.4 L74.7,56.1 L76.1,61.2 L77.6,66.6 L79.1,72.2 L80.5,78.1 L82.0,84.3 L83.5,90.5 L84.9,96.9 L86.4,103.4 L87.9,109.9 L89.3,116.4 L90.8,122.9 L92.3,129.2 L93.7,135.4 L95.2,141.5 L96.7,147.3 L98.1,152.8 L99.6,158.1 L101.1,163.1 L102.5,167.7 L104.0,171.9 L105.5,175.7 L106.9,179.1 L108.4,182.1 L109.9,184.6 L111.3,186.6 L112.8,188.2 L114.3,189.3 L115.7,189.9 L117.2,190.0 L118.7,189.6 L120.1,188.8 L121.6,187.5 L123.1,185.8 L124.5,183.6 L126.0,181.1 L127.5,178.2 L128.9,174.9 L130.4,171.3 L131.9,167.4 L133.3,163.2 L134.8,158.8 L136.3,154.2 L137.7,149.5 L139.2,144.6 L140.7,139.6 L142.1,134.6 L143.6,129.6 L145.1,124.6 L146.5,119.6 L148.0,114.8 L149.5,110.0 L150.9,105.5 L152.4,101.1 L153.9,97.0 L155.3,93.1 L156.8,89.5 L158.3,86.2 L159.7,83.3 L161.2,80.7 L162.7,78.5 L164.1,76.6 L165.6,75.1 L167.1,74.1 L168.5,73.4 L170.0,73.2 L171.5,73.3 L172.9,73.9 L174.4,74.9 L175.9,76.3 L177.3,78.0 L178.8,80.1 L180.3,82.6 L181.7,85.4 L183.2,88.5 L184.7,91.9 L186.1,95.6 L187.6,99.5 L189.1,103.6 L190.5,107.9 L192.0,112.4 L193.5,117.0 L194.9,121.6 L196.4,126.3 L197.9,131.1 L199.3,135.8 L200.8,140.6 L202.3,145.2 L203.7,149.7 L205.2,154.2 L206.7,158.4 L208.1,162.5 L209.6,166.4 L211.1,170.0 L212.5,173.4 L214.0,176.5 L215.5,179.3 L216.9,181.8 L218.4,184.0 L219.9,185.9 L221.3,187.4 L222.8,188.6 L224.3,189.4 L225.7,189.9 L227.2,190.0 L228.7,189.8 L230.1,189.2 L231.6,188.3 L233.1,187.1 L234.5,185.5 L236.0,183.7 L237.5,181.6 L238.9,179.2 L240.4,176.6 L241.9,173.8 L243.3,170.7 L244.8,167.5 L246.3,164.2 L247.7,160.7 L249.2,157.2 L250.7,153.6 L252.1,149.9 L253.6,146.2 L255.1,142.6 L256.5,138.9 L258.0,135.4 L259.5,131.9 L260.9,128.6 L262.4,125.4 L263.9,122.4 L265.3,119.5 L266.8,116.9 L268.3,114.5 L269.7,112.3 L271.2,110.4 L272.7,108.7 L274.1,107.3 L275.6,106.2 L277.1,105.4 L278.5,104.9 L280.0,104.7 L281.5,104.8 L282.9,105.2 L284.4,105.9 L285.9,106.9 L287.3,108.1 L288.8,109.6 L290.3,111.4 L291.7,113.4 L293.2,115.7 L294.7,118.1 L296.1,120.8 L297.6,123.6 L299.1,126.6 L300.5,129.8 L302.0,133.0 L303.5,136.3 L304.9,139.8 L306.4,143.2 L307.9,146.7 L309.3,150.1 L310.8,153.6 L312.3,157.0 L313.7,160.3 L315.2,163.5 L316.7,166.7 L318.1,169.6 L319.6,172.5 L321.1,175.2 L322.5,177.7 L324.0,179.9 L325.5,182.0 L326.9,183.9 L328.4,185.5 L329.9,186.9 L331.3,188.0 L332.8,188.9 L334.3,189.5 L335.7,189.9 L337.2,190.0 L338.7,189.9 L340.1,189.5 L341.6,188.8 L343.1,187.9 L344.5,186.8 L346.0,185.5 L347.5,184.0 L348.9,182.3 L350.4,180.4 L351.9,178.3 L353.3,176.1 L354.8,173.8 L356.3,171.4 L357.7,168.9 L359.2,166.3 L360.7,163.6 L362.1,161.0 L363.6,158.3 L365.1,155.6 L366.5,153.0 L368.0,150.4 L369.5,147.8 L370.9,145.4 L372.4,143.0 L373.9,140.8 L375.3,138.7 L376.8,136.8 L378.3,135.0 L379.7,133.4 L381.2,132.0 L382.7,130.7 L384.1,129.7 L385.6,128.9 L387.1,128.3 L388.5,127.9 L390.0,127.7 L391.5,127.8 L392.9,128.0 L394.4,128.5 L395.9,129.2 L397.3,130.1 L398.8,131.2 L400.3,132.5 L401.7,133.9 L403.2,135.6 L404.7,137.4 L406.1,139.3 L407.6,141.4 L409.1,143.5 L410.5,145.8 L412.0,148.2 L413.5,150.6 L414.9,153.1 L416.4,155.6 L417.9,158.1 L419.3,160.7 L420.8,163.2 L422.3,165.7 L423.7,168.1 L425.2,170.5 L426.7,172.7 L428.1,174.9 L429.6,177.0 L431.1,179.0 L432.5,180.8 L434.0,182.5 L435.5,184.0 L436.9,185.4 L438.4,186.6 L439.9,187.6 L441.3,188.5 L442.8,189.1 L444.3,189.6 L445.7,189.9 L447.2,190.0 L448.7,189.9 L450.1,189.6 L451.6,189.2 L453.1,188.6 L454.5,187.8 L456.0,186.8 L457.5,185.7 L458.9,184.5 L460.4,183.1 L461.9,181.6 L463.3,180.0 L464.8,178.4 L466.3,176.6 L467.7,174.8 L469.2,172.9 L470.7,170.9 L472.1,169.0 L473.6,167.0 L475.1,165.1 L476.5,163.1 L478.0,161.2 L479.5,159.4 L480.9,157.6 L482.4,155.9 L483.9,154.2 L485.3,152.7 L486.8,151.3 L488.3,150.0 L489.7,148.8 L491.2,147.7 L492.7,146.8 L494.1,146.1 L495.6,145.4 L497.1,145.0 L498.5,144.7 L500.0,144.5" class="w"/>
>
> <path d="M60.0,190.0 L61.5,189.7 L62.9,188.9 L64.4,187.5 L65.9,185.6 L67.3,183.2 L68.8,180.3 L70.3,177.0 L71.7,173.3 L73.2,169.1 L74.7,164.6 L76.1,159.8 L77.6,154.7 L79.1,149.3 L80.5,143.8 L82.0,138.1 L83.5,132.2 L84.9,126.4 L86.4,120.4 L87.9,114.5 L89.3,108.7 L90.8,102.9 L92.3,97.4 L93.7,91.9 L95.2,86.8 L96.7,81.8 L98.1,77.2 L99.6,72.9 L101.1,68.9 L102.5,65.3 L104.0,62.2 L105.5,59.4 L106.9,57.1 L108.4,55.3 L109.9,53.9 L111.3,53.0 L112.8,52.6 L114.3,52.7 L115.7,53.3 L117.2,54.3 L118.7,55.8 L120.1,57.7 L121.6,60.1 L123.1,62.9 L124.5,66.1 L126.0,69.7 L127.5,73.6 L128.9,77.8 L130.4,82.3 L131.9,87.1 L133.3,92.1 L134.8,97.3 L136.3,102.7 L137.7,108.1 L139.2,113.7 L140.7,119.3 L142.1,124.9 L143.6,130.4 L145.1,135.9 L146.5,141.3 L148.0,146.5 L149.5,151.6 L150.9,156.4 L152.4,161.1 L153.9,165.4 L155.3,169.5 L156.8,173.2 L158.3,176.6 L159.7,179.7 L161.2,182.4 L162.7,184.6 L164.1,186.5 L165.6,188.0 L167.1,189.1 L168.5,189.8 L170.0,190.0 L171.5,189.8 L172.9,189.3 L174.4,188.3 L175.9,187.0 L177.3,185.2 L178.8,183.2 L180.3,180.8 L181.7,178.1 L183.2,175.0 L184.7,171.8 L186.1,168.3 L187.6,164.6 L189.1,160.7 L190.5,156.6 L192.0,152.5 L193.5,148.2 L194.9,143.9 L196.4,139.6 L197.9,135.3 L199.3,131.0 L200.8,126.8 L202.3,122.7 L203.7,118.8 L205.2,115.0 L206.7,111.3 L208.1,107.9 L209.6,104.8 L211.1,101.9 L212.5,99.2 L214.0,96.9 L215.5,94.8 L216.9,93.1 L218.4,91.8 L219.9,90.7 L221.3,90.0 L222.8,89.7 L224.3,89.7 L225.7,90.1 L227.2,90.8 L228.7,91.9 L230.1,93.3 L231.6,95.0 L233.1,97.0 L234.5,99.3 L236.0,101.9 L237.5,104.7 L238.9,107.8 L240.4,111.1 L241.9,114.6 L243.3,118.2 L244.8,122.0 L246.3,125.9 L247.7,129.9 L249.2,133.9 L250.7,138.0 L252.1,142.1 L253.6,146.1 L255.1,150.1 L256.5,154.1 L258.0,157.9 L259.5,161.6 L260.9,165.2 L262.4,168.6 L263.9,171.8 L265.3,174.7 L266.8,177.5 L268.3,180.0 L269.7,182.3 L271.2,184.2 L272.7,185.9 L274.1,187.4 L275.6,188.5 L277.1,189.3 L278.5,189.8 L280.0,190.0 L281.5,189.9 L282.9,189.5 L284.4,188.8 L285.9,187.9 L287.3,186.6 L288.8,185.2 L290.3,183.4 L291.7,181.5 L293.2,179.3 L294.7,176.9 L296.1,174.4 L297.6,171.7 L299.1,168.9 L300.5,165.9 L302.0,162.9 L303.5,159.8 L304.9,156.7 L306.4,153.5 L307.9,150.4 L309.3,147.2 L310.8,144.2 L312.3,141.2 L313.7,138.3 L315.2,135.5 L316.7,132.8 L318.1,130.3 L319.6,128.0 L321.1,125.8 L322.5,123.9 L324.0,122.2 L325.5,120.7 L326.9,119.4 L328.4,118.4 L329.9,117.6 L331.3,117.1 L332.8,116.8 L334.3,116.8 L335.7,117.0 L337.2,117.5 L338.7,118.3 L340.1,119.3 L341.6,120.5 L343.1,121.9 L344.5,123.6 L346.0,125.5 L347.5,127.5 L348.9,129.8 L350.4,132.1 L351.9,134.7 L353.3,137.3 L354.8,140.1 L356.3,142.9 L357.7,145.8 L359.2,148.8 L360.7,151.7 L362.1,154.7 L363.6,157.7 L365.1,160.6 L366.5,163.5 L368.0,166.3 L369.5,169.0 L370.9,171.6 L372.4,174.1 L373.9,176.5 L375.3,178.7 L376.8,180.7 L378.3,182.5 L379.7,184.2 L381.2,185.7 L382.7,186.9 L384.1,188.0 L385.6,188.8 L387.1,189.4 L388.5,189.8 L390.0,190.0 L391.5,189.9 L392.9,189.7 L394.4,189.2 L395.9,188.5 L397.3,187.6 L398.8,186.6 L400.3,185.3 L401.7,183.9 L403.2,182.3 L404.7,180.6 L406.1,178.8 L407.6,176.8 L409.1,174.8 L410.5,172.6 L412.0,170.4 L413.5,168.2 L414.9,165.9 L416.4,163.6 L417.9,161.3 L419.3,159.0 L420.8,156.7 L422.3,154.5 L423.7,152.4 L425.2,150.4 L426.7,148.4 L428.1,146.6 L429.6,144.9 L431.1,143.3 L432.5,141.9 L434.0,140.6 L435.5,139.5 L436.9,138.5 L438.4,137.8 L439.9,137.2 L441.3,136.8 L442.8,136.6 L444.3,136.5 L445.7,136.7 L447.2,137.0 L448.7,137.6 L450.1,138.3 L451.6,139.2 L453.1,140.2 L454.5,141.4 L456.0,142.8 L457.5,144.2 L458.9,145.9 L460.4,147.6 L461.9,149.4 L463.3,151.4 L464.8,153.4 L466.3,155.4 L467.7,157.5 L469.2,159.7 L470.7,161.9 L472.1,164.0 L473.6,166.2 L475.1,168.3 L476.5,170.5 L478.0,172.5 L479.5,174.5 L480.9,176.4 L482.4,178.2 L483.9,180.0 L485.3,181.6 L486.8,183.1 L488.3,184.4 L489.7,185.7 L491.2,186.7 L492.7,187.7 L494.1,188.5 L495.6,189.1 L497.1,189.5 L498.5,189.8 L500.0,190.0" class="d"/>
>
> <path d="M60.0,30.0 L61.5,30.0 L62.9,30.0 L64.4,30.0 L65.9,30.0 L67.3,30.1 L68.8,30.2 L70.3,30.3 L71.7,30.4 L73.2,30.5 L74.7,30.7 L76.1,31.0 L77.6,31.2 L79.1,31.6 L80.5,31.9 L82.0,32.3 L83.5,32.8 L84.9,33.3 L86.4,33.9 L87.9,34.5 L89.3,35.1 L90.8,35.8 L92.3,36.6 L93.7,37.4 L95.2,38.2 L96.7,39.1 L98.1,40.0 L99.6,41.0 L101.1,42.0 L102.5,43.0 L104.0,44.1 L105.5,45.2 L106.9,46.3 L108.4,47.4 L109.9,48.5 L111.3,49.7 L112.8,50.8 L114.3,52.0 L115.7,53.1 L117.2,54.3 L118.7,55.4 L120.1,56.5 L121.6,57.6 L123.1,58.7 L124.5,59.7 L126.0,60.8 L127.5,61.8 L128.9,62.7 L130.4,63.6 L131.9,64.5 L133.3,65.4 L134.8,66.2 L136.3,66.9 L137.7,67.6 L139.2,68.3 L140.7,68.9 L142.1,69.5 L143.6,70.0 L145.1,70.5 L146.5,70.9 L148.0,71.3 L149.5,71.6 L150.9,71.9 L152.4,72.2 L153.9,72.4 L155.3,72.6 L156.8,72.8 L158.3,72.9 L159.7,73.0 L161.2,73.1 L162.7,73.1 L164.1,73.1 L165.6,73.2 L167.1,73.2 L168.5,73.2 L170.0,73.2 L171.5,73.2 L172.9,73.2 L174.4,73.2 L175.9,73.2 L177.3,73.2 L178.8,73.3 L180.3,73.4 L181.7,73.5 L183.2,73.6 L184.7,73.7 L186.1,73.9 L187.6,74.1 L189.1,74.3 L190.5,74.6 L192.0,74.9 L193.5,75.2 L194.9,75.6 L196.4,76.0 L197.9,76.4 L199.3,76.9 L200.8,77.4 L202.3,77.9 L203.7,78.5 L205.2,79.1 L206.7,79.8 L208.1,80.4 L209.6,81.1 L211.1,81.9 L212.5,82.6 L214.0,83.4 L215.5,84.2 L216.9,85.0 L218.4,85.8 L219.9,86.6 L221.3,87.5 L222.8,88.3 L224.3,89.1 L225.7,90.0 L227.2,90.8 L228.7,91.6 L230.1,92.5 L231.6,93.3 L233.1,94.1 L234.5,94.8 L236.0,95.6 L237.5,96.3 L238.9,97.0 L240.4,97.7 L241.9,98.3 L243.3,98.9 L244.8,99.5 L246.3,100.1 L247.7,100.6 L249.2,101.1 L250.7,101.5 L252.1,102.0 L253.6,102.3 L255.1,102.7 L256.5,103.0 L258.0,103.3 L259.5,103.5 L260.9,103.8 L262.4,104.0 L263.9,104.1 L265.3,104.3 L266.8,104.4 L268.3,104.5 L269.7,104.6 L271.2,104.6 L272.7,104.7 L274.1,104.7 L275.6,104.7 L277.1,104.7 L278.5,104.7 L280.0,104.7 L281.5,104.7 L282.9,104.7 L284.4,104.7 L285.9,104.7 L287.3,104.8 L288.8,104.8 L290.3,104.8 L291.7,104.9 L293.2,105.0 L294.7,105.1 L296.1,105.2 L297.6,105.3 L299.1,105.5 L300.5,105.7 L302.0,105.9 L303.5,106.1 L304.9,106.4 L306.4,106.7 L307.9,107.0 L309.3,107.4 L310.8,107.7 L312.3,108.1 L313.7,108.6 L315.2,109.0 L316.7,109.5 L318.1,110.0 L319.6,110.5 L321.1,111.0 L322.5,111.5 L324.0,112.1 L325.5,112.7 L326.9,113.3 L328.4,113.9 L329.9,114.5 L331.3,115.1 L332.8,115.7 L334.3,116.3 L335.7,116.9 L337.2,117.5 L338.7,118.1 L340.1,118.7 L341.6,119.3 L343.1,119.9 L344.5,120.5 L346.0,121.0 L347.5,121.5 L348.9,122.1 L350.4,122.5 L351.9,123.0 L353.3,123.5 L354.8,123.9 L356.3,124.3 L357.7,124.7 L359.2,125.0 L360.7,125.4 L362.1,125.7 L363.6,126.0 L365.1,126.2 L366.5,126.5 L368.0,126.7 L369.5,126.9 L370.9,127.0 L372.4,127.2 L373.9,127.3 L375.3,127.4 L376.8,127.5 L378.3,127.6 L379.7,127.6 L381.2,127.7 L382.7,127.7 L384.1,127.7 L385.6,127.7 L387.1,127.7 L388.5,127.7 L390.0,127.7 L391.5,127.7 L392.9,127.7 L394.4,127.7 L395.9,127.7 L397.3,127.8 L398.8,127.8 L400.3,127.8 L401.7,127.9 L403.2,127.9 L404.7,128.0 L406.1,128.1 L407.6,128.2 L409.1,128.3 L410.5,128.4 L412.0,128.6 L413.5,128.8 L414.9,129.0 L416.4,129.2 L417.9,129.4 L419.3,129.6 L420.8,129.9 L422.3,130.2 L423.7,130.5 L425.2,130.8 L426.7,131.2 L428.1,131.5 L429.6,131.9 L431.1,132.3 L432.5,132.7 L434.0,133.1 L435.5,133.5 L436.9,133.9 L438.4,134.4 L439.9,134.8 L441.3,135.3 L442.8,135.7 L444.3,136.2 L445.7,136.6 L447.2,137.0 L448.7,137.5 L450.1,137.9 L451.6,138.4 L453.1,138.8 L454.5,139.2 L456.0,139.6 L457.5,140.0 L458.9,140.4 L460.4,140.7 L461.9,141.1 L463.3,141.4 L464.8,141.7 L466.3,142.0 L467.7,142.3 L469.2,142.6 L470.7,142.8 L472.1,143.0 L473.6,143.2 L475.1,143.4 L476.5,143.6 L478.0,143.8 L479.5,143.9 L480.9,144.0 L482.4,144.1 L483.9,144.2 L485.3,144.3 L486.8,144.4 L488.3,144.4 L489.7,144.4 L491.2,144.5 L492.7,144.5 L494.1,144.5 L495.6,144.5 L497.1,144.5 L498.5,144.5 L500.0,144.5" class="t"/>
>
> <text x="54" y="35" class="l" text-anchor="end">100%</text>
>
> <text x="54" y="194" class="l" text-anchor="end">0</text>
>
> <text x="280" y="208" class="l" text-anchor="middle">1 cycle</text>
>
> <text x="500" y="208" class="l" text-anchor="end">2 cycles</text>
>
> <line x1="280" y1="186" x2="280" y2="194" class="t"/>
>
> <text x="66" y="20" class="l" text-anchor="start">capacitor full</text>
>
> <text x="120" y="226" class="l" text-anchor="middle">inductor full</text>
>
> <line x1="118" y1="212" x2="118" y2="60" class="t"/>
>
> </svg>
>
> {{< /circuit >}}
>
> A charged capacitor connected to an inductor starts to discharge. When its voltage reaches zero, the inductor's current is at its peak and holds the energy. The current keeps flowing and charges the capacitor the other way. A full cycle takes \(2\pi\sqrt{LC}\), and the energy moves from one part to the other in a quarter of that.
>
> Setting the two energies equal gives the peak current:
>
> $$\tfrac{1}{2}CV^2 = \tfrac{1}{2}LI^2$$
>
> $$I_{peak} = \frac{V_{peak}}{Z_0}, \qquad Z_0 = \sqrt{\frac{L}{C}}$$
>
> \(Z_0\) is the **characteristic impedance** of the tank. For 10 µH and 1 nF it is 100 Ω, so a tank charged to 100 V rings at 1.6 MHz with a peak current of 1 A.
>
> [Q]({{< relref "/docs/fundamentals/ac-impedance/resonance-and-q" >}}) says how much survives each trip. The energy left after one cycle is about \(e^{-2\pi/Q}\):
>
> \| Q \| Energy left after one cycle \|
>
> \|---\|---\|
>
> \| 5 \| 28% \|
>
> \| 10 \| 53% \|
>
> \| 100 \| 94% \|
>
> ## Why Converters Use It: Soft Switching
>
> A MOSFET's output capacitance charges to the supply voltage while the transistor is off. In **hard switching**, the transistor turns on and burns that stored energy in its own channel. With 200 pF at 400 V, treated as a fixed capacitance:
>
> $$\tfrac{1}{2}CV^2 = 16\ \mathrm{\mu J}$$
>
> per switching, or 1.6 W at 100 kHz.
>
> This is in addition to the loss from voltage and current overlapping during the switching edge. Both rise with frequency, which limits how small the magnetics can get.
>
> **Zero-voltage switching (ZVS)** has an inductor pull the charge out first. During a short dead time, when both transistors in a half-bridge are off, the inductor's current swings the switch node to the other rail. The next transistor then turns on with almost no voltage across it.
>
> It only works if there is enough current. For a half-bridge with 200 pF per transistor at 400 V and 0.5 A in the inductor:
>
> $$t_{dead} \ge \frac{2 C V}{I} = 320\ \text{ns}$$
>
> The matching trick, **zero-current switching (ZCS)**, turns a device off when its current has already reached zero. It mainly helps diodes and IGBTs.
>
> ## Where It Shows Up
>
> ### Quasi-Resonant Flyback
>
> After a flyback transformer has emptied its energy, its magnetizing inductance rings with the switch's capacitance. A quasi-resonant controller waits for the bottom of a ring, the "valley", before it turns on. The voltage is lower there, so less energy is lost.
>
> ### LLC Converter
>
> Named after its three resonant parts: a series inductor \(L_r\), the transformer's magnetizing inductance \(L_m\), and a series capacitor \(C_r\). A half-bridge drives them with a square wave, and the output is controlled by changing the frequency, not the duty cycle.
>
> $$f_r = \frac{1}{2\pi\sqrt{L_r C_r}}$$
>
> $$f_p = \frac{1}{2\pi\sqrt{(L_r + L_m) C_r}}$$
>
> With \(L_r\) = 50 µH, \(L_m\) = 250 µH, and \(C_r\) = 47 nF, those are 104 kHz and 42 kHz.
>
> - **At \(f_r\)**, \(L_r\) and \(C_r\) cancel, so the tank's gain is close to 1 at any load. Converters are usually designed to run near here
>
> - **Above \(f_r\)**, the gain falls below 1
>
> - **Below \(f_r\)**, the gain can rise above 1, up to a peak that depends on load
>
> Two "parasitics" become useful parts. Magnetizing current provides the current for ZVS, even at no load. Leakage inductance can serve as \(L_r\), so some LLC transformers are wound to have *more* leakage. TI's [LLC design guide](https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/1024/slup263.pdf), ST's [AN2644](https://www.st.com/resource/en/application_note/cd00174208-an-introduction-to-llc-resonant-halfbridge-converter-stmicroelectronics.pdf), and onsemi's [AN-4151](https://www.onsemi.com/pub/Collateral/AN-4151.pdf) go further.
>
> ### Wireless Power
>
> Two coils separated by air are a transformer with very poor coupling. Most of each coil's inductance is leakage, which would block the current. A capacitor on each side resonates with that inductance and cancels it.
>
> With the best possible load, the efficiency of the coils depends only on the coupling \(k\) and the Q of each coil ([derivation](https://pmc.ncbi.nlm.nih.gov/articles/PMC3969023)):
>
> $$\eta_{max} = \frac{x^2}{\left(1+\sqrt{1+x^2}\right)^2}$$
>
> $$x = k\sqrt{Q_1 Q_2}$$
>
> With a Q of 100 in both coils:
>
> \| Coupling k \| Best efficiency of the coils \|
>
> \|---\|---\|
>
> \| 0.3 \| 94% \|
>
> \| 0.05 \| 67% \|
>
> \| 0.01 \| 17% \|
>
> High Q makes up for poor coupling, but only so far. Resonance does not create energy or improve the coupling. It cancels the reactance that was in the way.
>
> ## Tips
>
> - **Choose capacitors for current as well as voltage** — the whole circulating current flows in a resonant capacitor. C0G ceramic and polypropylene film have low loss. X7R loses capacitance under voltage, which moves the resonance
>
> - **Expect the tank's resonance to be off by the tolerances** — 10% on both L and C moves the frequency by up to about 10%
>
> - **Compare switching loss saved with conduction loss added** — circulating current heats the windings and transistors even when it delivers no power
>
> ## Caveats
>
> - **An LLC converter must stay on the inductive side of its gain peak** — on the other side, ZVS is lost and the transistors can fail. An overload or a sagging input can push it there
>
> - **ZVS is easily lost at light load** — in converters that depend on load current for it, there may be too little to swing the node. The output capacitance also varies strongly with voltage, so the fixed-value estimate above is only a guide
>
> - **The gain of exactly 1 is for an ideal tank** — leakage on the secondary side raises it a little
>
> - **Two strongly coupled resonant coils split into two resonances** — moving the coils closer can *reduce* the power at the original frequency
>
> **Warning**
>
> **A resonant circuit can hold much more voltage than its supply.** At resonance, a series tank multiplies the drive voltage by Q: 12 V into a tank with a Q of 50 puts about 600 V across the capacitor. Rate the parts and probes for the tank voltage, not the supply. In a mains-powered converter the tank is also live, and the bulk capacitor stays charged after the power is removed.
>
> **Warning**
>
> **Wireless power coils heat metal nearby.** Coins, keys, and rings between the coils can get hot enough to burn. Commercial chargers include foreign object detection. A bare experimental coil has none.
>
> ## In Practice
>
> - **A switch node that slopes to the other rail before the gate rises** shows ZVS. A node that jumps as the gate rises shows hard switching
>
> - **A rounded, near-sine current in a power converter** usually indicates a resonant design, not a failing inductor
>
> - **A resonant converter whose frequency moves with load or input voltage** is regulating normally
>
> - **A wireless link that weakens when one coil is moved closer** is often showing frequency splitting, not a fault

## Volt-Second Balance

- [ ] Checked · [`content/docs/fundamentals/magnetics-in-practice/volt-second-balance.md`](../../content/docs/fundamentals/magnetics-in-practice/volt-second-balance.md)

### 1. 

**Before**

> *(nothing)*

**After**

> ---
>
> title: "Volt-Second Balance"
>
> weight: 7
>
> ---
>
> {{< katex >}}{{< /katex >}}
>
> # Volt-Second Balance
>
> Voltage multiplied by time sets how far the flux in a core moves. That one idea gives the duty cycle of every basic switching converter. It also explains why a transformer saturates at low frequency, why flux "walks" in a bridge converter, and why inrush depends on when the switch closes.
>
> ## Volts × Time = Flux
>
> Rearranging the inductor and transformer equations:
>
> $$\int V\,dt = L\,\Delta I = N A_e\,\Delta B$$
>
> A volt-second is a unit of flux linkage. 10 V for 1 µs and 1 V for 10 µs move the core by the same amount. The core does not "see" voltage or time separately, only their product.
>
> ## The Balance Rule
>
> In steady state, every switching cycle looks like the last, so the inductor current must end each cycle where it began. The volt-seconds that pushed it up must equal the volt-seconds that brought it down:
>
> $$\int_0^T V_L\,dt = 0$$
>
> **The average voltage across an ideal inductor in steady state is zero.** If it is not, the current climbs every cycle until something else stops it: resistance, a current limit, or a failed switch.
>
> ## Deriving the Buck Converter
>
> A buck converter turns 12 V into 5 V at 100 kHz, with ideal parts.
>
> - **Switch on:** the inductor sees 12 − 5 = **+7 V**, for a time \(DT\)
>
> - **Switch off:** the inductor sees **−5 V**, for the rest, \((1-D)T\)
>
> Balance requires
>
> $$(V_{in} - V_{out})\,D = V_{out}\,(1-D)$$
>
> which gives
>
> $$D = \frac{V_{out}}{V_{in}} = \frac{5}{12} = 0.417$$
>
> {{< circuit caption="Inductor voltage and current in the 12 V to 5 V buck example, at 100 kHz with 22 µH. The two shaded areas in each cycle are equal: 29.2 V·µs up, 29.2 V·µs down. Calculated." >}}
>
> <svg viewBox="0 0 540 265" width="540" height="265" role="img" aria-label="Inductor voltage and current over two switching cycles" style="max-width:100%;height:auto">
>
> <style>.w{stroke:currentColor;stroke-width:2;fill:none}.t{stroke:currentColor;stroke-width:1;fill:none;opacity:.5}.d{stroke:currentColor;stroke-width:2;fill:none;stroke-dasharray:6 4}.a{fill:currentColor;opacity:.15}.l{font-family:Georgia,serif;font-size:13px;fill:currentColor}</style>
>
> <line x1="60" y1="80" x2="510" y2="80" class="t"/>
>
> <rect x="60.0" y="31.0" width="91.7" height="49" class="a"/>
>
> <rect x="151.7" y="80" width="128.3" height="35" class="a"/>
>
> <rect x="280.0" y="31.0" width="91.7" height="49" class="a"/>
>
> <rect x="371.7" y="80" width="128.3" height="35" class="a"/>
>
> <path d="M60.0,31.0 L151.7,31.0 L151.7,115.0 L280.0,115.0 L280.0,31.0 L371.7,31.0 L371.7,115.0 L500.0,115.0" class="w"/>
>
> <path d="M60.0,230.0 L151.7,180.0 L280.0,230.0 L371.7,180.0 L500.0,230.0" class="w"/>
>
> <text x="54" y="35" class="l" text-anchor="end">+7 V</text>
>
> <text x="54" y="84" class="l" text-anchor="end">0</text>
>
> <text x="54" y="119" class="l" text-anchor="end">−5 V</text>
>
> <text x="105.83333333333334" y="60" class="l" text-anchor="middle">29.2 V·µs</text>
>
> <text x="215.46666666666667" y="102" class="l" text-anchor="middle">29.2 V·µs</text>
>
> <text x="105.83333333333334" y="20" class="l" text-anchor="middle">on 4.17 µs</text>
>
> <text x="215.46666666666667" y="70" class="l" text-anchor="middle">off 5.83 µs</text>
>
> <text x="54" y="184" class="l" text-anchor="end">+0.66 A</text>
>
> <text x="54" y="234" class="l" text-anchor="end">−0.66 A</text>
>
> <line x1="60" y1="205" x2="510" y2="205" class="t"/>
>
> <text x="515" y="200" class="l" text-anchor="end">I load</text>
>
> <text x="285" y="257" class="l" text-anchor="middle">time</text>
>
> </svg>
>
> {{< /circuit >}}
>
> The on-time is 4.17 µs, so the area is 7 V × 4.17 µs = 29.2 V·µs. The same area gives the ripple current. With 22 µH:
>
> $$\Delta I = \frac{29.2\ \mathrm{V \cdot \mu s}}{22\ \mathrm{\mu H}} = 1.33\ \text{A peak-to-peak}$$
>
> Load current does not appear anywhere in the duty cycle. In an ideal converter, a heavier load moves the whole current waveform up, and leaves its shape alone.
>
> ## The Other Topologies
>
> The same two steps work each time: write the inductor voltage in each state, then make the areas equal.
>
> \| Topology \| Switch on \| Switch off \| Result \|
>
> \|---\|---\|---\|---\|
>
> \| Buck \| \(V_{in} - V_{out}\) \| \(-V_{out}\) \| \(V_{out} = D\,V_{in}\) \|
>
> \| Boost \| \(V_{in}\) \| \(V_{in} - V_{out}\) \| \(V_{out} = V_{in}/(1-D)\) \|
>
> \| Inverting buck-boost (output as a magnitude) \| \(V_{in}\) \| \(-V_{out}\) \| \(V_{out} = V_{in}\,D/(1-D)\) \|
>
> \| Flyback (seen from the primary) \| \(V_{in}\) \| \(-V_{out}\,N_p/N_s\) \| \(V_{out} = V_{in}\,\dfrac{N_s}{N_p}\,\dfrac{D}{1-D}\) \|
>
> A boost from 5 V to 12 V needs \(D\) = 1 − 5/12 = 0.583. The check is 5 V × 5.83 µs = 7 V × 4.17 µs = 29.2 V·µs.
>
> These results assume **continuous conduction**, where the inductor current never stops. At light load in a converter with a diode, the current can reach zero and stay there. Balance still holds, but there is now a third interval with 0 V across the inductor, so the simple formulas no longer apply and the duty cycle depends on load.
>
> ## Transformers: Volt-Seconds Set the Flux
>
> For a sine wave, the volt-seconds in each half-cycle give the classic transformer equation:
>
> $$B_{peak} = \frac{V_{rms}}{4.44\,f\,N\,A_e}$$
>
> A mains primary with 300 turns on a 10 cm² core gives, by calculation:
>
> \| Applied \| Peak flux density \|
>
> \|---\|---\|
>
> \| 120 V, 60 Hz \| 1.50 T \|
>
> \| 120 V, 50 Hz \| 1.80 T: at or near saturation \|
>
> \| 120 V, 20 Hz \| 4.5 T: impossible, so the core saturates hard \|
>
> **Load current is not in the equation.** The secondary's ampere-turns are cancelled by extra primary current. Overloading a transformer overheats it, but does not saturate it. In fact, the voltage dropped in the primary's resistance lowers the core flux slightly. Too much voltage, too low a frequency, or DC in a winding does saturate it.
>
> ## Core Reset
>
> A transformer driven by pulses of one polarity has to be given its volt-seconds back before the next pulse. This is **core reset**. A forward converter does it with a third winding, a clamp, or a resonant circuit. With a reset winding that has the same number of turns as the primary, the core needs as much time to reset as it had to charge, so the duty cycle must stay below 50%.
>
> ## Flux Walking
>
> Bridge and push-pull converters drive the core both ways, and the two pulses are never exactly equal. The difference is left in the core each cycle.
>
> A calculated example: a 48 V full bridge at 100 kHz, 10 turns on a 100 mm² core, with one pulse 50 ns longer than the other.
>
> - Left over each cycle: 48 V × 50 ns = 2.4 V·µs
>
> - Flux density shift: 2.4 V·µs / (10 × 100 mm²) = **2.4 mT per cycle**
>
> - With 0.2 T to spare, saturation arrives in about 83 cycles, or **0.8 ms**
>
> That is the worst case. Real circuits have some self-correction, because the side with more magnetizing current also loses more voltage in its resistance. The usual cures are a series capacitor in a full bridge, which blocks DC, or peak current-mode control, which ends the longer pulse early.
>
> ## Tips
>
> - **Check a converter's duty cycle against the ideal formula** — a real buck runs a few percent higher, to make up for switch, diode, and winding losses. A large difference means that something else is going on
>
> - **Look for a volt-second rating on gate-drive and pulse transformers** — it is given as V·µs or ET. Pulse voltage times pulse width must stay below it
>
> - **Size a core at the lowest frequency and the highest voltage** — that is where the volt-seconds are largest
>
> ## Caveats
>
> - **A real inductor's average voltage is not quite zero** — it equals the average current times the winding resistance, plus small effects from core loss
>
> - **Mains transformers rated for 60 Hz only can overheat on 50 Hz** — the volt-seconds per half-cycle rise by 20%. A 50/60 Hz rating means that the core was sized for it
>
> - **Transients break the balance on purpose** — after a load step the controller changes the duty cycle so that the current can move. Volt-second balance describes steady state only
>
> - **Capacitors follow a matching rule** — in steady state the average *current* in a capacitor is zero. Finding a converter's currents needs both rules
>
> **Warning**
>
> **An ordinary scope probe can't go straight across an inductor in a converter.** Its ground clip is connected to earth, and can short the switch node or the output. In a mains-powered converter, that can be explosive. Use a properly rated differential probe. See [Isolation or Differential]({{< relref "/docs/measurement/safety-high-energy/isolation-differential" >}}).
>
> ## In Practice
>
> - **An inductor current that climbs every cycle** shows volt-seconds out of balance. It commonly appears during startup or a shorted output, when there is too little output voltage to bring the current back down
>
> - **A step in the inductor voltage down to zero, with ringing, before the cycle ends** is a converter in discontinuous conduction, not a fault
>
> - **Alternate current pulses of different height in a push-pull converter** often show flux walking. In current-mode control, they can also be subharmonic oscillation
>
> - **A transformer that is hot and buzzing with no load** points to too many volt-seconds: too high a voltage, too low a frequency, or DC on the winding

## Inductors

- [ ] Checked · [`content/docs/fundamentals/passive-components/inductors.md`](../../content/docs/fundamentals/passive-components/inductors.md)

### 1. The Basic Relationship

**Before**

> *(nothing)*

**After**

> Read the other way, voltage multiplied by time sets how far the current moves. In a converter running steadily, those volt-seconds must cancel over each cycle, and that is where duty cycle formulas come from. See [Volt-Second Balance]({{< relref "../magnetics-in-practice/volt-second-balance" >}}).

### 2. Stored Energy

**Before**

> *(nothing)*

**After**

> In an inductor with a gapped core, most of that energy is in the air gap. See [Flux, Reluctance & the B-H Loop]({{< relref "../magnetics-in-practice/flux-and-the-bh-loop" >}}).

### 3. Coupled Inductors

**Before**

> *(nothing)*

**After**

> ## Coupled Inductors
>
> When two coils share flux, a changing current in one induces a voltage in the other. **Mutual inductance**, M, is the size of that effect:
>
> V₁ = L₁ × (dI₁/dt) + M × (dI₂/dt)
>
> V₂ = M × (dI₁/dt) + L₂ × (dI₂/dt)
>
> M = k × √(L₁ × L₂)
>
> The coupling coefficient k runs from 0 (no shared flux) to 1 (all of it shared). The + signs assume that both currents enter at the dotted ends. If one enters at the undotted end, the M terms become negative.
>
> Two coils connected in series show the effect clearly:
>
> - **Aiding** (flux adds): L = L₁ + L₂ + 2M
>
> - **Opposing** (flux cancels): L = L₁ + L₂ − 2M
>
> For two 100 µH windings with k = 0.98, M is 98 µH. In series they give 396 µH one way round and 4 µH the other. This is also a way to measure coupling with an LCR meter: M = (L_aiding − L_opposing) / 4.
>
> A transformer follows the same equations. The difference is the job. A transformer passes energy straight through, and ideally stores none. A coupled inductor is meant to store energy, so it usually has a gapped or powdered core.
>
> \| Where \| What the coupling does \|
>
> \|---\|---\|
>
> \| Flyback converter \| Energy goes in through one winding and comes out of the other \|
>
> \| SEPIC converter \| One core replaces two, with less ripple current \|
>
> \| Common-mode choke \| Load current's flux cancels. Only common-mode noise sees the inductance \|
>
> \| Multiphase buck \| Phases share flux, which cuts ripple without slowing the response \|
>
> The part of the flux that isn't shared is [leakage inductance]({{< relref "../magnetics-in-practice/leakage-and-ringing" >}}).

## data/glossary.json

- [ ] Checked · [`data/glossary.json`](../../data/glossary.json)

### 1. 

**Before**

> *(nothing)*

**After**

> ]
>
> },
>
> {
>
> "term": "B-H loop",
>
> "definition": "A plot of flux density against field strength in a magnetic material. Its flat top is saturation, and its area is the energy lost in each cycle.",
>
> "anchor": "b-h-loop",
>
> "aliases": [
>
> "B-H curve",
>
> "Hysteresis loop"

### 2. 

**Before**

> *(nothing)*

**After**

> "term": "Coercivity",
>
> "definition": "The reverse magnetic field needed to bring the flux in a magnetized material back to zero.",
>
> "anchor": "coercivity"
>
> },
>
> {

### 3. 

**Before**

> *(nothing)*

**After**

> "term": "Core reset",
>
> "definition": "Returning a transformer core to its starting flux before the next pulse, so that flux does not build up.",
>
> "anchor": "core-reset"
>
> },
>
> {

### 4. 

**Before**

> *(nothing)*

**After**

> },
>
> {
>
> "term": "Coupled inductor",
>
> "definition": "Two or more windings that share flux and are meant to store energy. A flyback transformer is one.",
>
> "anchor": "coupled-inductor",
>
> "aliases": [
>
> "Coupled inductors"
>
> ]

### 5. 

**Before**

> *(nothing)*

**After**

> "term": "Flux density",
>
> "definition": "Magnetic flux per unit area, measured in tesla. Core materials saturate at a certain flux density.",
>
> "anchor": "flux-density"
>
> },
>
> {

### 6. 

**Before**

> *(nothing)*

**After**

> },
>
> {
>
> "term": "Flux walking",
>
> "definition": "A drift of core flux toward saturation, caused by slightly unequal volt-seconds in the two halves of a push-pull or bridge converter.",
>
> "anchor": "flux-walking"

### 7. 

**Before**

> *(nothing)*

**After**

> "term": "Leakage inductance",
>
> "definition": "Inductance from flux that does not link both windings of a transformer. It causes voltage spikes and ringing when current is interrupted.",
>
> "anchor": "leakage-inductance"
>
> },
>
> {
>
> "term": "LLC converter",
>
> "definition": "A resonant converter that uses two inductances and a capacitor to switch its transistors at almost zero voltage. Frequency controls the output.",
>
> "anchor": "llc-converter"
>
> },
>
> {

### 8. 

**Before**

> *(nothing)*

**After**

> },
>
> {
>
> "term": "Magnetizing inductance",
>
> "definition": "The inductance of a transformer winding with no load connected. Its current creates the core flux.",
>
> "anchor": "magnetizing-inductance",
>
> "aliases": [
>
> "Magnetizing current"
>
> ]

### 9. 

**Before**

> *(nothing)*

**After**

> "term": "Reluctance",
>
> "definition": "Opposition to magnetic flux along a path. An air gap has far more than the same length of core.",
>
> "anchor": "reluctance"
>
> },
>
> {
>
> "term": "Remanence",
>
> "definition": "The flux density left in a magnetic material when the current returns to zero.",
>
> "anchor": "remanence",
>
> "aliases": [
>
> "Residual magnetization"
>
> ]
>
> },
>
> {

### 10. 

**Before**

> *(nothing)*

**After**

> "term": "Volt-second balance",
>
> "definition": "The rule that an ideal inductor has zero average voltage in steady state. It gives the duty cycle of a switching converter.",
>
> "anchor": "volt-second-balance"
>
> },
>
> {

### 11. 

**Before**

> "anchor": "zero"

**After**

> "anchor": "zero",
>
> "skipPatterns": [
>
> "\\b(is\|to\|from\|at\|reach\|reaches\|reached\|of\|almost\|not quite\|near\|than\|has\|with) zero\\b",
>
> "\\bzero[- ](volt\|current\|average\|crossing)"
>
> ]

### 12. 

**Before**

> *(nothing)*

**After**

> },
>
> {
>
> "term": "Zero-voltage switching",
>
> "definition": "Turning a transistor on when there is almost no voltage across it, so that little energy is lost.",
>
> "anchor": "zero-voltage-switching",
>
> "aliases": [
>
> "ZVS",
>
> "Soft switching"
>
> ]
