---
title: "Flux, Reluctance & the B-H Loop"
weight: 4
review:
  status: in-progress
  method: [source-checked, calculated]
  notes: "Written with the model and checked by it. No bench measurements."
  date: "2026-12-29"
---
{{< katex >}}{{< /katex >}}

# Flux, Reluctance & the B-H Loop

Current in a coil magnetizes the core. Flux is the result. Almost everything else in this section, from saturation to core loss to inrush, is a statement about how much flux there is and how the core material responds to it.

## The Four Quantities

| Quantity | Symbol | Unit | What it describes |
|---|---|---|---|
| Magnetomotive force | \(NI\) | ampere-turns | The push: turns times current |
| Field strength | \(H\) | A/m | The push per meter of magnetic path |
| Flux density | \(B\) | tesla (T) | The response at one place in the core |
| Flux | \(\Phi\) | weber (Wb) | The total through the whole cross-section |

They connect in a chain. For a core with path length \(l_e\) and cross-section \(A_e\):

$$H = \frac{NI}{l_e} \qquad B = \mu_0 \mu_r H$$

$$\Phi = B A_e$$

Permeability, \(\mu_r\), is how much more flux the material gives than air for the same push. Power ferrite is around 2,000. Air is 1.

**The core material limits B, not flux or current.** That is why saturation is quoted in tesla, and why a bigger cross-section carries more flux before it saturates.

## Two Ways to Look at Flux

The same flux can be worked out from either side of the winding:

$$N\Phi = L I \qquad\qquad V = N\frac{d\Phi}{dt}$$

The first starts from current, and suits an inductor, where the circuit sets the current. The second is Faraday's law. It starts from voltage and time, and suits a transformer, where the circuit sets the voltage. Both are always true. [Volt-Second Balance]({{< relref "volt-second-balance" >}}) follows the second one.

## Reluctance: Ohm's Law for Flux

Reluctance is how hard it is to push flux along a path:

$$\mathcal{R} = \frac{l}{\mu_0 \mu_r A} \qquad \Phi = \frac{NI}{\mathcal{R}}$$

$$L = \frac{N^2}{\mathcal{R}}$$

Ampere-turns act like voltage, flux like current, and reluctance like resistance. Reluctances in series add. The comparison has one limit: a resistor turns energy into heat, but reluctance does not. A gap *stores* energy.

Because permeability is in the denominator, a very short air gap can outweigh a long core. Half a millimeter of air is as hard to cross as one meter of ferrite with \(\mu_r\) = 2,000.

## Why a Gap Stores More Energy

This is the part that seems backwards. Adding a gap *lowers* the inductance, yet the part can store far more energy.

A calculated example uses a ferrite core with \(A_e\) = 100 mm², \(l_e\) = 70 mm, \(\mu_r\) = 2,000, and 20 turns, held to 0.3 T:

| | No gap | 0.5 mm gap |
|---|---|---|
| Reluctance | 0.279 × 10⁶ A/Wb | 4.26 × 10⁶ A/Wb |
| Inductance | 1,436 µH | 94 µH |
| Current at 0.3 T | 0.42 A | 6.4 A |
| Energy at 0.3 T, ½LI² | 0.13 mJ | 1.9 mJ |

Inductance falls by a factor of 15, but the current allowed rises by 15. Energy depends on current squared, so it also rises by 15.

The energy is mostly in the air. Energy per volume is

$$\frac{B^2}{2\mu_0\mu_r}$$

and \(B\) is about the same in the gap as in the core. The gap's low permeability therefore gives it 2,000 times the energy density. In this example the gap is under 1% of the volume and holds 93% of the energy.

The gap also steadies the inductance. If the ferrite's permeability falls by 25%, the ungapped inductance falls by 25%, but the gapped inductance falls by only about 2%.

The figures ignore fringing, where flux bulges out around the gap. Fringing makes the real inductance somewhat higher than this.

## The B-H Loop

{{< circuit caption="Left: a B-H loop. Right: the same material with and without an air gap (its width left out). The gap tilts the curve, so more ampere-turns are needed to reach the same flux density. Sketches, not a real material." >}}
<svg viewBox="0 0 610 255" width="610" height="255" role="img" aria-label="Two plots of flux density against magnetizing force" style="max-width:100%;height:auto">
<style>.w{stroke:currentColor;stroke-width:2;fill:none}.t{stroke:currentColor;stroke-width:1;fill:none;opacity:.5}.d{stroke:currentColor;stroke-width:2;fill:none;stroke-dasharray:6 4}.a{fill:currentColor;opacity:.15}.l{font-family:Georgia,serif;font-size:13px;fill:currentColor}</style>
<line x1="30" y1="120" x2="270" y2="120" class="t"/>
<line x1="150" y1="15" x2="150" y2="225" class="t"/>
<path d="M60.0,202.9 L62.2,202.6 L64.5,202.2 L66.8,201.8 L69.0,201.3 L71.2,200.8 L73.5,200.2 L75.8,199.6 L78.0,198.8 L80.2,197.9 L82.5,196.9 L84.8,195.8 L87.0,194.6 L89.2,193.1 L91.5,191.6 L93.8,189.8 L96.0,187.8 L98.2,185.5 L100.5,183.1 L102.8,180.3 L105.0,177.3 L107.2,174.0 L109.5,170.4 L111.8,166.5 L114.0,162.3 L116.2,157.7 L118.5,153.0 L120.8,147.9 L123.0,142.6 L125.2,137.1 L127.5,131.5 L129.8,125.8 L132.0,120.0 L134.2,114.2 L136.5,108.5 L138.8,102.9 L141.0,97.4 L143.2,92.1 L145.5,87.0 L147.8,82.3 L150.0,77.7 L152.2,73.5 L154.5,69.6 L156.8,66.0 L159.0,62.7 L161.2,59.7 L163.5,56.9 L165.8,54.5 L168.0,52.2 L170.2,50.2 L172.5,48.4 L174.8,46.9 L177.0,45.4 L179.2,44.2 L181.5,43.1 L183.8,42.1 L186.0,41.2 L188.2,40.4 L190.5,39.8 L192.8,39.2 L195.0,38.7 L197.2,38.2 L199.5,37.8 L201.8,37.4 L204.0,37.1 L206.2,36.9 L208.5,36.6 L210.8,36.4 L213.0,36.2 L215.2,36.1 L217.5,35.9 L219.8,35.8 L222.0,35.7 L224.2,35.6 L226.5,35.6 L228.8,35.5 L231.0,35.4 L233.2,35.4 L235.5,35.3 L237.8,35.3 L240.0,35.2" class="w"/>
<path d="M60.0,204.8 L62.2,204.7 L64.5,204.7 L66.8,204.6 L69.0,204.6 L71.2,204.5 L73.5,204.4 L75.8,204.4 L78.0,204.3 L80.2,204.2 L82.5,204.1 L84.8,203.9 L87.0,203.8 L89.2,203.6 L91.5,203.4 L93.8,203.1 L96.0,202.9 L98.2,202.6 L100.5,202.2 L102.8,201.8 L105.0,201.3 L107.2,200.8 L109.5,200.2 L111.8,199.6 L114.0,198.8 L116.2,197.9 L118.5,196.9 L120.8,195.8 L123.0,194.6 L125.2,193.1 L127.5,191.6 L129.8,189.8 L132.0,187.8 L134.2,185.5 L136.5,183.1 L138.8,180.3 L141.0,177.3 L143.2,174.0 L145.5,170.4 L147.8,166.5 L150.0,162.3 L152.2,157.7 L154.5,153.0 L156.8,147.9 L159.0,142.6 L161.2,137.1 L163.5,131.5 L165.8,125.8 L168.0,120.0 L170.2,114.2 L172.5,108.5 L174.8,102.9 L177.0,97.4 L179.2,92.1 L181.5,87.0 L183.8,82.3 L186.0,77.7 L188.2,73.5 L190.5,69.6 L192.8,66.0 L195.0,62.7 L197.2,59.7 L199.5,56.9 L201.8,54.5 L204.0,52.2 L206.2,50.2 L208.5,48.4 L210.8,46.9 L213.0,45.4 L215.2,44.2 L217.5,43.1 L219.8,42.1 L222.0,41.2 L224.2,40.4 L226.5,39.8 L228.8,39.2 L231.0,38.7 L233.2,38.2 L235.5,37.8 L237.8,37.4 L240.0,37.1" class="w"/>
<text x="268" y="136" class="l" text-anchor="end">H</text>
<text x="158" y="24" class="l" text-anchor="start">B</text>
<circle cx="150" cy="77.7" r="4" fill="currentColor"/>
<text x="142" y="74" class="l" text-anchor="end">remanence</text>
<circle cx="132" cy="120" r="4" fill="currentColor"/>
<text x="126" y="138" class="l" text-anchor="end">coercivity</text>
<text x="238" y="28" class="l" text-anchor="middle">saturation</text>
<text x="150" y="245" class="l" text-anchor="middle">The loop</text>
<line x1="320" y1="120" x2="590" y2="120" class="t"/>
<line x1="455" y1="15" x2="455" y2="225" class="t"/>
<path d="M397.8,201.9 L400.7,201.3 L403.5,200.5 L406.4,199.5 L409.2,198.3 L412.1,196.9 L415.0,195.3 L417.8,193.2 L420.7,190.9 L423.5,188.0 L426.4,184.7 L429.3,180.9 L432.1,176.4 L435.0,171.4 L437.8,165.6 L440.7,159.3 L443.6,152.3 L446.4,144.8 L449.3,136.8 L452.1,128.5 L455.0,120.0 L457.9,111.5 L460.7,103.2 L463.6,95.2 L466.4,87.7 L469.3,80.7 L472.2,74.4 L475.0,68.6 L477.9,63.6 L480.7,59.1 L483.6,55.3 L486.5,52.0 L489.3,49.1 L492.2,46.8 L495.0,44.7 L497.9,43.1 L500.8,41.7 L503.6,40.5 L506.5,39.5 L509.3,38.7 L512.2,38.1" class="w"/>
<path d="M332.6,201.9 L336.0,201.3 L339.5,200.5 L343.1,199.5 L346.9,198.3 L350.9,196.9 L355.1,195.3 L359.6,193.2 L364.3,190.9 L369.4,188.0 L374.9,184.7 L380.8,180.9 L387.2,176.4 L394.1,171.4 L401.5,165.6 L409.5,159.3 L417.9,152.3 L426.7,144.8 L435.9,136.8 L445.4,128.5 L455.0,120.0 L464.6,111.5 L474.1,103.2 L483.3,95.2 L492.1,87.7 L500.5,80.7 L508.5,74.4 L515.9,68.6 L522.8,63.6 L529.2,59.1 L535.1,55.3 L540.6,52.0 L545.7,49.1 L550.4,46.8 L554.9,44.7 L559.1,43.1 L563.1,41.7 L566.9,40.5 L570.5,39.5 L574.0,38.7 L577.4,38.1" class="d"/>
<text x="588" y="136" class="l" text-anchor="end">N × I</text>
<text x="463" y="24" class="l" text-anchor="start">B</text>
<text x="449" y="50" class="l" text-anchor="end">no gap</text>
<text x="545" y="92" class="l" text-anchor="start">gapped</text>
<text x="455" y="245" class="l" text-anchor="middle">What a gap does</text>
</svg>
{{< /circuit >}}

\(B = \mu H\) is a straight line, and real cores do not follow one. The curve flattens at high field, which is saturation. It also takes a different path on the way down than on the way up. That lag is **hysteresis**, and it gives the loop its width.

Three points on the loop have names:

- **Saturation flux density** (\(B_{sat}\)): where more push gives almost no more flux
- **Remanence** (\(B_r\)): the flux left when the current returns to zero
- **Coercivity** (\(H_c\)): the reverse field needed to bring the flux back to zero

The area inside the loop is energy lost as heat, per unit volume, once every cycle. A *soft* magnetic material has a narrow loop, and suits inductors and transformers. A *hard* magnetic material has a wide loop, and suits permanent magnets.

For scale, the [TDK N87](https://www.tdk-electronics.tdk.com/download/528882/71e02c7b9384de1331b3f625ce4b2123/pdf-n87.pdf) power ferrite is specified at 490 mT at 25 °C and 390 mT at 100 °C, with a coercivity of 21 A/m and 13 A/m. The large drop in \(B_{sat}\) is why saturation has to be checked hot.

Each point on the loop explains a problem covered elsewhere:

| Part of the loop | What it causes |
|---|---|
| The flat top | [Saturation]({{< relref "saturation" >}}) |
| The area inside | [Hysteresis loss]({{< relref "winding-and-core-losses" >}}) |
| Remanence | [Inrush current]({{< relref "inrush-current" >}}) that varies from one switch-on to the next |
| The curved sides | Distortion in audio transformers |

## Tips

- **Use the inductance factor when the datasheet gives one** — inductance is \(A_L N^2\), with \(A_L\) usually in nH per turn squared. It already includes the core's gap
- **Work out B from volts and time for a transformer, and from current for an inductor** — each uses the quantity the circuit actually sets
- **Use the hot saturation figure** — the 100 °C value for ferrite, not the headline 25 °C one

## Caveats

- **Permeability is not a constant** — it changes with flux level, temperature, frequency, and DC bias. The "initial permeability" in a datasheet applies to very small signals
- **A gap does not raise the saturation flux density** — the material still saturates at the same B. The gap raises the *current* needed to get there
- **A gap does not help a transformer driven by a fixed voltage** — volts, time, turns, and area set its AC flux swing, and none of those change. The gap only raises the magnetizing current, although it does help the core tolerate DC in the winding
- **CGS units are still common** — 1 T is 10,000 gauss, and 1 oersted is about 79.6 A/m. Confusing them gives answers wrong by large factors

## In Practice

- **Two cores that look identical but measure very different inductance** often differ only in the gap, which can be hidden in the center leg
- **Inductance that changes after a core is reassembled** usually points to the gap. A speck of dirt or an uneven glue line between the halves acts as one
- **A screwdriver that stays magnetized after touching a magnet** is showing remanence, and tapping or demagnetizing it moves it around its B-H loop
