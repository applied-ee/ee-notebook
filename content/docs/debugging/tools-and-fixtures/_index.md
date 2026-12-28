---
title: "Tools & Fixtures for Debugging"
weight: 45
bookCollapseSection: true
review:
  status: in-progress
  method: [calculated]
  notes: "Model-led first pass. Safety content: still needs approval by a working engineer."
  date: "2026-12-28"
---

# Tools & Fixtures for Debugging

This page is about what gets set up *before* the debug session begins — the physical fixtures, accessories, and habits that make debugging possible and safe. For how to actually use instruments and interpret readings, see the [Measurement & Test]({{< relref "/docs/measurement" >}}) section.

For fixture builds tailored to specific DUTs, see the sub-pages below.

## Current-Limited Power Supply

The single most important debugging fixture. A bench supply with adjustable current limiting catches shorts before they cascade into secondary damage.

**Basic procedure:** Set the voltage to the DUT's expected rail, then set the current limit to something reasonable — maybe 100–200 mA for a low-power board, or whatever the design's expected draw is plus a modest margin. Power on and watch the current reading *before probing*.

What the current reading reveals immediately:

- **Near zero** — board might not be drawing at all (open connection, protection circuit tripping, bad solder joint on power input)
- **Expected range** — good sign, proceed with debugging
- **Slammed against the current limit** — something is pulling hard. The supply is protecting the board. Don't raise the limit — investigate first
- **Slowly climbing** — thermal issue, latch-up in progress, or a component heating up and drawing more current as it warms

The current-limited supply turns a potential smoke event into useful diagnostic information. It's the difference between "I plugged it in and something popped" and "I plugged it in and it immediately drew 1.2 A on a board that should pull 80 mA."

## Inline Fuses & Sacrificial Protection

Even with a current-limited supply, there are situations where additional protection matters — especially when powering from wall adapters, batteries, or anything that can source serious current.

**Inline fuse holders** — A fuse holder in series with the power lead. Fast-blow fuses for sensitive circuits, slow-blow for anything with inrush (motors, big capacitors). Keep a few common values on hand (250 mA, 500 mA, 1 A, 2 A).

**Resettable polyfuses (PTCs)** — Useful for semi-permanent protection during development. They increase resistance when current exceeds the trip point, then reset when power is removed. Slower than a real fuse, but no replacement needed after each trip. Good for development boards; not a substitute for proper fusing in a final design.

**Sacrificial adapters** — A fused banana-to-barrel adapter, or a breakout cable with a fuse inline, protects both the DUT and the bench supply's output. Especially useful when powering something unfamiliar for the first time.

The goal is always the same: blow something cheap and replaceable instead of something expensive and soldered down.

## Series Resistor Tricks

A 10–100 Ω resistor in series with a power rail during first power-up of a new or repaired board. Simple, effective, and underused.

**What it does:**

- **Limits inrush current** — even if there's a dead short, the resistor caps the current to V/R. A 47 Ω resistor on a 5 V rail limits a hard short to about 100 mA
- **Provides a current-sense point** — measure the voltage drop across the resistor. Divide by resistance to get current. No need for a current clamp or breaking the circuit for a DMM
- **Buys time to react** — instead of instant damage, the result is a hot resistor and a sagging rail. There is time to notice and power down, if the resistor is rated for it

**When to remove it:** Once the board powers up without excessive current draw and basic functions work. The voltage drop across the resistor will sag the rail and may cause brownout resets or unreliable behavior in normal operation.

**When to leave it in:** During repeated power cycles during rework — keep it in until the repair is verified. The annoyance of a slightly sagging rail is nothing compared to burning a second component.

**Size the resistor for a dead short:** P = V²/R. A small resistor can glow, smoke, or start a fire:

| Supply | Resistor | Power into a short |
|--------|----------|--------------------|
| 3.3 V | 47 Ω | 0.23 W |
| 5 V | 47 Ω | 0.53 W |
| 12 V | 47 Ω | 3.1 W |
| 5 V | 10 Ω | 2.5 W |
| 12 V | 10 Ω | 14 W |

Pick a rating of at least twice the figure, and keep it off the bench surface. If the circuit needs more current, use a beefier resistor or reduce the resistance — but at that point the "is it shorted?" phase is probably over.

**Dim bulb tester — the same idea at higher power:** For mains-powered equipment (home amplifiers, power supplies, tube gear), wire an incandescent light bulb in series with the AC input. If the circuit is healthy, the bulb glows dimly or not at all — the load draws normally and most of the voltage drops across the circuit. If there's a short, the bulb lights up fully and absorbs the fault current instead of the circuit. A 60–100 W bulb is typical for mains work. For 12 V car amplifiers, a 12 V automotive tail light or headlamp bulb does the same job. Same principle as the series resistor, except that a filament's resistance rises 10 to 15 times as it heats, so it hardly hinders a small load and holds back a large one. It limits fault current but gives no protection from shock: everything on the mains side is still live. See [Dim Bulb Tester]({{< relref "dim-bulb-tester" >}}).

## Probing Fixtures

Hands-free access to circuit nodes makes debugging dramatically easier. Holding a probe in each hand while also pressing a button or reading a screen is a recipe for frustration and unreliable measurements.

**Clip leads and IC grabbers** — Alligator clips for larger connections, IC test clips (grabbers) for DIP and SOIC pins. Not great for high-frequency work, but fine for DC, low-speed logic, and power rails.

**Micro-hooks** — Smaller and more precise than IC grabbers. Good for individual pins, test points, and component leads. Can stay attached during other tasks.

**Scope ground springs** — The short ground spring that replaces the alligator clip ground lead on an oscilloscope probe. This matters for signal fidelity: the long ground lead forms a loop antenna that picks up noise and rings on fast edges. For anything above a few MHz, use the ground spring. The difference in measurement quality is dramatic.

**PCBite-style probing arms** — Magnetic-base articulating arms with spring-loaded probe tips. Set them on the board and walk away — they hold contact hands-free. Invaluable for monitoring multiple points simultaneously or for measurements that take a while to set up.

The common thread: anything that frees both hands and maintains stable contact with the circuit improves both measurement quality and the ability to think about what the readings mean.

## UART / Debug Header Habits

For embedded work, the cheapest and most reliable debug interface is a serial console. It works when JTAG won't connect, when the debugger is confused, and when the goal is just to see what the firmware is doing.

**Always break out UART TX/RX/GND** — On any custom board, bring these signals to a header or test pads. Even if they're not needed now, they will be later. Three signals, three pads — minimal board space.

**Header patterns:**

- **0.1" pin header** — The default. Easy to connect with Dupont jumper wires. 3-pin or 4-pin (add VCC to power the adapter from the board)
- **Tag-Connect** — Pogo-pin footprint with no installed header. Saves board space, especially on small or dense designs. Needs the matching cable, but worth it for production and tight layouts

**USB-serial adapters** — Keep a few on hand. CP2102 or CH340-based adapters are cheap and well-supported. Know which ones work with the host OS without driver hassles. Label them if there are several (especially if some are 3.3 V and some are 5 V — connecting a 5 V adapter to a 3.3 V target is a bad day).

**Why serial console wins:** It's asynchronous, requires no special host software beyond a terminal emulator, survives firmware crashes (the last output before the crash is still visible), and works across every microcontroller family. When everything else is broken, serial still works.

## Known-Good Cables & Spares Box

A cable that hasn't been verified is a suspect, not a tool.

**Known-good cables** — Test USB cables, barrel jack cables, SPI/I2C jumper wires, and scope probe cables. Label the ones that pass. When debugging, always reach for a known-good cable first. An intermittent cable wastes more time than almost any circuit fault.

**What to keep on hand:**

- USB cables (A-to-B, A-to-C, A-to-micro) — verified for both power and data
- Dupont jumper wires — a set of M-M, M-F, F-F in a few lengths
- Barrel jack adapters in common sizes (2.1 mm, 2.5 mm)
- Breadboard and a few common passives (resistors: 100 Ω, 1 kΩ, 10 kΩ, 100 kΩ; caps: 100 nF, 10 µF, 100 µF)
- Spare LEDs and current-limiting resistors for quick indicators
- A few spare voltage regulators (LM7805, AMS1117-3.3, or whatever the common projects use)

**Labeling matters** — A drawer full of unlabeled cables is a drawer full of suspects. Mark known-good cables with a bit of tape or a cable tag. Mark known-bad cables by throwing them away — a flaky cable in the spares box will eventually get used by accident.

The goal is to eliminate the test setup itself as a variable. When the cables, adapters, and fixtures are trusted, attention can focus on the actual circuit.

## DUT-Specific Fixtures

The general fixtures above apply to everything. The pages below cover purpose-built test setups for specific device types.

- **[Adjustable Load Bank]({{< relref "adjustable-load-bank" >}})** — Loading power supplies and batteries
- **[Amplifier Dummy Load]({{< relref "amplifier-dummy-load" >}})** — Building and using a resistive dummy load for amplifier testing
- **[Breakout and Adapter Cables]({{< relref "breakout-adapter-cables" >}})** — Connecting instruments to circuits
- **[Capacitor Substitution Box]({{< relref "capacitor-substitution-box" >}})** — Trying capacitor values
- **[Current Shunt Fixture]({{< relref "current-shunt-fixture" >}})** — Measuring current as a voltage
- **[Decade Resistance Box]({{< relref "decade-resistance-box" >}})** — Trying resistor values
- **[Dim Bulb Tester]({{< relref "dim-bulb-tester" >}})** — Limiting fault current in mains equipment
- **[Isolation Transformer]({{< relref "isolation-transformer" >}})** — Separating equipment from mains earth
- **[Loopback Plugs]({{< relref "loopback-plugs" >}})** — Testing an interface against itself
- **[Signal Injector]({{< relref "signal-injector" >}})** — Feeding a test tone into a stage
- **[Signal Tracer]({{< relref "signal-tracer" >}})** — Listening to a stage
- **[Variac]({{< relref "variac" >}})** — Adjusting mains voltage
