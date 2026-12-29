---
title: "Volt-Second Balance"
weight: 7
review:
  status: in-progress
  method: [source-checked, calculated]
  notes: "Written with the model and checked by it. No bench measurements. Safety content: still needs approval by a working engineer."
  date: "2026-12-29"
---
{{< katex >}}{{< /katex >}}

# Volt-Second Balance

Voltage multiplied by time sets how far the flux in a core moves. That one idea gives the duty cycle of every basic switching converter. It also explains why a transformer saturates at low frequency, why flux "walks" in a bridge converter, and why inrush depends on when the switch closes.

## Volts × Time = Flux

Rearranging the inductor and transformer equations:

$$\int V\,dt = L\,\Delta I = N A_e\,\Delta B$$

A volt-second is a unit of flux linkage. 10 V for 1 µs and 1 V for 10 µs move the core by the same amount. The core does not "see" voltage or time separately, only their product.

## The Balance Rule

In steady state, every switching cycle looks like the last, so the inductor current must end each cycle where it began. The volt-seconds that pushed it up must equal the volt-seconds that brought it down:

$$\int_0^T V_L\,dt = 0$$

**The average voltage across an ideal inductor in steady state is zero.** If it is not, the current climbs every cycle until something else stops it: resistance, a current limit, or a failed switch.

## Deriving the Buck Converter

A buck converter turns 12 V into 5 V at 100 kHz, with ideal parts.

- **Switch on:** the inductor sees 12 − 5 = **+7 V**, for a time \(DT\)
- **Switch off:** the inductor sees **−5 V**, for the rest, \((1-D)T\)

Balance requires

$$(V_{in} - V_{out})\,D = V_{out}\,(1-D)$$

which gives

$$D = \frac{V_{out}}{V_{in}} = \frac{5}{12} = 0.417$$

{{< circuit caption="Inductor voltage and current in the 12 V to 5 V buck example, at 100 kHz with 22 µH. The two shaded areas in each cycle are equal: 29.2 V·µs up, 29.2 V·µs down. Calculated." >}}
<svg viewBox="0 0 540 265" width="540" height="265" role="img" aria-label="Inductor voltage and current over two switching cycles" style="max-width:100%;height:auto">
<style>.w{stroke:currentColor;stroke-width:2;fill:none}.t{stroke:currentColor;stroke-width:1;fill:none;opacity:.5}.d{stroke:currentColor;stroke-width:2;fill:none;stroke-dasharray:6 4}.a{fill:currentColor;opacity:.15}.l{font-family:Georgia,serif;font-size:13px;fill:currentColor}</style>
<line x1="60" y1="80" x2="510" y2="80" class="t"/>
<rect x="60.0" y="31.0" width="91.7" height="49" class="a"/>
<rect x="151.7" y="80" width="128.3" height="35" class="a"/>
<rect x="280.0" y="31.0" width="91.7" height="49" class="a"/>
<rect x="371.7" y="80" width="128.3" height="35" class="a"/>
<path d="M60.0,31.0 L151.7,31.0 L151.7,115.0 L280.0,115.0 L280.0,31.0 L371.7,31.0 L371.7,115.0 L500.0,115.0" class="w"/>
<path d="M60.0,230.0 L151.7,180.0 L280.0,230.0 L371.7,180.0 L500.0,230.0" class="w"/>
<text x="54" y="35" class="l" text-anchor="end">+7 V</text>
<text x="54" y="84" class="l" text-anchor="end">0</text>
<text x="54" y="119" class="l" text-anchor="end">−5 V</text>
<text x="105.83333333333334" y="60" class="l" text-anchor="middle">29.2 V·µs</text>
<text x="215.46666666666667" y="102" class="l" text-anchor="middle">29.2 V·µs</text>
<text x="105.83333333333334" y="20" class="l" text-anchor="middle">on 4.17 µs</text>
<text x="215.46666666666667" y="70" class="l" text-anchor="middle">off 5.83 µs</text>
<text x="54" y="184" class="l" text-anchor="end">+0.66 A</text>
<text x="54" y="234" class="l" text-anchor="end">−0.66 A</text>
<line x1="60" y1="205" x2="510" y2="205" class="t"/>
<text x="515" y="200" class="l" text-anchor="end">I load</text>
<text x="285" y="257" class="l" text-anchor="middle">time</text>
</svg>
{{< /circuit >}}

The on-time is 4.17 µs, so the area is 7 V × 4.17 µs = 29.2 V·µs. The same area gives the ripple current. With 22 µH:

$$\Delta I = \frac{29.2\ \mathrm{V \cdot \mu s}}{22\ \mathrm{\mu H}} = 1.33\ \text{A peak-to-peak}$$

Load current does not appear anywhere in the duty cycle. In an ideal converter, a heavier load moves the whole current waveform up, and leaves its shape alone.

## The Other Topologies

The same two steps work each time: write the inductor voltage in each state, then make the areas equal.

| Topology | Switch on | Switch off | Result |
|---|---|---|---|
| Buck | \(V_{in} - V_{out}\) | \(-V_{out}\) | \(V_{out} = D\,V_{in}\) |
| Boost | \(V_{in}\) | \(V_{in} - V_{out}\) | \(V_{out} = V_{in}/(1-D)\) |
| Inverting buck-boost (output as a magnitude) | \(V_{in}\) | \(-V_{out}\) | \(V_{out} = V_{in}\,D/(1-D)\) |
| Flyback (seen from the primary) | \(V_{in}\) | \(-V_{out}\,N_p/N_s\) | \(V_{out} = V_{in}\,\dfrac{N_s}{N_p}\,\dfrac{D}{1-D}\) |

A boost from 5 V to 12 V needs \(D\) = 1 − 5/12 = 0.583. The check is 5 V × 5.83 µs = 7 V × 4.17 µs = 29.2 V·µs.

These results assume **continuous conduction**, where the inductor current never stops. At light load in a converter with a diode, the current can reach zero and stay there. Balance still holds, but there is now a third interval with 0 V across the inductor, so the simple formulas no longer apply and the duty cycle depends on load.

## Transformers: Volt-Seconds Set the Flux

For a sine wave, the volt-seconds in each half-cycle give the classic transformer equation:

$$B_{peak} = \frac{V_{rms}}{4.44\,f\,N\,A_e}$$

A mains primary with 300 turns on a 10 cm² core gives, by calculation:

| Applied | Peak flux density |
|---|---|
| 120 V, 60 Hz | 1.50 T |
| 120 V, 50 Hz | 1.80 T: at or near saturation |
| 120 V, 20 Hz | 4.5 T: impossible, so the core saturates hard |

**Load current is not in the equation.** The secondary's ampere-turns are cancelled by extra primary current. Overloading a transformer overheats it, but does not saturate it. In fact, the voltage dropped in the primary's resistance lowers the core flux slightly. Too much voltage, too low a frequency, or DC in a winding does saturate it.

## Core Reset

A transformer driven by pulses of one polarity has to be given its volt-seconds back before the next pulse. This is **core reset**. A forward converter does it with a third winding, a clamp, or a resonant circuit. With a reset winding that has the same number of turns as the primary, the core needs as much time to reset as it had to charge, so the duty cycle must stay below 50%.

## Flux Walking

Bridge and push-pull converters drive the core both ways, and the two pulses are never exactly equal. The difference is left in the core each cycle.

A calculated example: a 48 V full bridge at 100 kHz, 10 turns on a 100 mm² core, with one pulse 50 ns longer than the other.

- Left over each cycle: 48 V × 50 ns = 2.4 V·µs
- Flux density shift: 2.4 V·µs / (10 × 100 mm²) = **2.4 mT per cycle**
- With 0.2 T to spare, saturation arrives in about 83 cycles, or **0.8 ms**

That is the worst case. Real circuits have some self-correction, because the side with more magnetizing current also loses more voltage in its resistance. The usual cures are a series capacitor in a full bridge, which blocks DC, or peak current-mode control, which ends the longer pulse early.

## Tips

- **Check a converter's duty cycle against the ideal formula** — a real buck runs a few percent higher, to make up for switch, diode, and winding losses. A large difference means that something else is going on
- **Look for a volt-second rating on gate-drive and pulse transformers** — it is given as V·µs or ET. Pulse voltage times pulse width must stay below it
- **Size a core at the lowest frequency and the highest voltage** — that is where the volt-seconds are largest

## Caveats

- **A real inductor's average voltage is not quite zero** — it equals the average current times the winding resistance, plus small effects from core loss
- **Mains transformers rated for 60 Hz only can overheat on 50 Hz** — the volt-seconds per half-cycle rise by 20%. A 50/60 Hz rating means that the core was sized for it
- **Transients break the balance on purpose** — after a load step the controller changes the duty cycle so that the current can move. Volt-second balance describes steady state only
- **Capacitors follow a matching rule** — in steady state the average *current* in a capacitor is zero. Finding a converter's currents needs both rules

> [!WARNING]
> **An ordinary scope probe can't go straight across an inductor in a converter.** Its ground clip is connected to earth, and can short the switch node or the output. In a mains-powered converter, that can be explosive. Use a properly rated differential probe. See [Isolation or Differential]({{< relref "/docs/measurement/safety-high-energy/isolation-differential" >}}).

## In Practice

- **An inductor current that climbs every cycle** shows volt-seconds out of balance. It commonly appears during startup or a shorted output, when there is too little output voltage to bring the current back down
- **A step in the inductor voltage down to zero, with ringing, before the cycle ends** is a converter in discontinuous conduction, not a fault
- **Alternate current pulses of different height in a push-pull converter** often show flux walking. In current-mode control, they can also be subharmonic oscillation
- **A transformer that is hot and buzzing with no load** points to too many volt-seconds: too high a voltage, too low a frequency, or DC on the winding
