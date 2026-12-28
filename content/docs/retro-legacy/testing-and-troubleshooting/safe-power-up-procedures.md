---
title: "Safe Power-Up Procedures"
weight: 10
review:
  status: in-progress
  method: [source-checked]
  notes: "Model-led first pass. Safety content: still needs approval by a working engineer."
  date: "2026-12-28"
---

# Safe Power-Up Procedures

Applying full line voltage to an unknown or long-dormant board is the fastest way to turn a repairable fault into a catastrophic one. A controlled power-up sequence limits the damage from shorted components, failed capacitors, or degraded insulation.

## Visual and Sensory Inspection First

> [!WARNING]
> **Unplug the equipment and check for stored charge before inspecting it.** Large capacitors can hold a dangerous voltage for a long time. Discharge them through a resistor and confirm with a meter, and do it again after every power-up, before reaching inside.

Before applying any power:

- Inspect the board under magnification for obvious damage — bulging or leaking electrolytic capacitors, burnt resistors, cracked solder joints, corrosion around battery holders, heat discoloration on the PCB
- Check for loose hardware, broken traces, or solder bridges (especially on boards that have been previously repaired)
- Smell the board — charred components and leaked electrolyte have distinctive odors that indicate prior failure even when visual damage is not obvious

## Variac Bring-Up

A variable autotransformer (variac) allows gradual increase of the AC supply voltage from zero to full line voltage while monitoring current draw.

This suits equipment with a mains transformer and linear supply. Don't use it on switching supplies: as the input voltage falls they draw *more* current to deliver the same power, and may fail or refuse to start. For those, use a dim bulb tester with a larger bulb (some still won't start through it), or feed the low-voltage side from a bench supply.

- Start at zero volts and increase slowly (5-10 V per step), pausing at each step to monitor current draw on an ammeter in series with the supply
- At each voltage step, check for unusual heat generation (with an infrared thermometer or thermal camera — never by touch, because the equipment is live), smell, and smoke
- If current draw is abnormally high at low voltage, stop and investigate before increasing further — a shorted rectifier, failed filter capacitor, or shorted transformer winding will draw excessive current even at reduced voltage
- Switch off, unplug, and discharge before touching any part
- The variac does not provide isolation from mains — use with an isolation transformer when working on mains-referenced equipment

## Current-Limited Supply Bring-Up

For DC-powered boards, a bench supply with adjustable current limiting serves the same role as a variac. Set the current limit to the board's expected idle draw (or lower if unknown), then increase the voltage gradually.

- If the supply hits current limit immediately at low voltage, something on the board is shorted or heavily loading the rail
- A board that draws expected current at rated voltage but consumes increasing current over minutes may have a thermally unstable component entering runaway

## Dim Bulb Tester

An incandescent light bulb in series with the AC line limits inrush current to whatever the bulb draws at full brightness. A 60 W bulb limits current to roughly 500 mA at 120 VAC.

- It must be an incandescent (or halogen) bulb. LED and CFL bulbs do not limit current this way
- If the bulb glows dimly and the equipment powers up, the board is drawing normal current
- If the bulb glows at full brightness, the equipment has a near-short somewhere in the power supply — the bulb is absorbing most of the power and protecting the board from further damage
- A dim bulb tester is a cheap, always-available alternative to a variac for initial screening, though it provides less control over the voltage ramp

> [!WARNING]
> **A dim bulb tester gives no isolation.** It and the equipment under test are at mains voltage even when the bulb is dark. Build it in a grounded enclosure with a proper outlet, as described in [Dim Bulb Tester]({{< relref "/docs/debugging/tools-and-fixtures/dim-bulb-tester" >}}), not from loose wiring.

## Tips

- **A dim bulb tester is cheap to build** and prevents the most common beginner mistake: applying full power to a board with a shorted component and destroying additional parts in the process
- **Record the current draw at each voltage step during a variac bring-up** — these numbers become the baseline for verifying the repair and for any future troubleshooting of the same equipment

## Caveats

- **A variac does not provide isolation** — it is an autotransformer with a direct electrical connection between input and output. Working on mains-referenced equipment through a variac without an isolation transformer is a shock hazard. Use an isolation transformer when working on exposed mains-referenced circuits, and still treat every point as live: it does not protect someone who touches two points at different voltages, an RCD or GFCI will not trip, and an earthed scope ends the isolation

## In Practice

- **A power supply that current-limits on the bench supply at well below rated voltage** usually has a shorted rectifier diode or a failed electrolytic capacitor with near-zero impedance — measure across the diode bridge and check the main filter cap before investigating further
