---
title: "Worked Mini-Patterns"
weight: 50
review:
  status: in-progress
  method: [source-checked, calculated]
  notes: "Model-led first pass. Safety content: still needs approval by a working engineer."
  date: "2026-12-28"
---

# Worked Mini-Patterns

These are conceptual interface patterns -- not complete schematics, but the essential topology for each common scenario.

## MCU ↔ RS-232

**The problem:** RS-232 swings ±3V to ±15V. MCU UART is 0/3.3V. Direct connection destroys the MCU.

**Pattern:**

```
RS-232 device                              MCU (3.3V)
  TX ────── MAX3232 R_IN ─── R_OUT ──── UART RX
  RX ────── MAX3232 T_OUT ── T_IN ───── UART TX
  GND ───── MAX3232 GND ─────────────── GND
                     │
                   3.3V (C1–C4 charge pump caps per datasheet)
```

- The MAX3232 handles all level translation and generates at least ±5V (±5.4V typical) from 3.3V using internal charge pumps
- For one-off bench connections, a USB-serial adapter replaces all of this with a single module, as long as it has true RS-232 levels (normally one with a DB-9 plug). A bare FTDI or CP2102 module has logic-level pins, and RS-232 will destroy it
- If the RS-232 device is far away (long cable), add bidirectional TVS diodes with a standoff voltage of 15V or more on the RS-232 side for transient protection. RS-485 parts such as the SM712 don't fit: they start to conduct below -7V, inside the normal RS-232 swing

**Watch for:** Null modem vs. straight-through wiring. On a DB-9 connector, a DTE device (like a PC) transmits on pin 3 and receives on pin 2, and a DCE device does the reverse. On DB-25 the two pins are the other way round: DTE transmits on pin 2. If both devices are DTE, a null modem crossover (TX to RX, RX to TX) is needed. Getting this wrong does not cause damage but nothing communicates.

## MCU ↔ 4–20 mA Current Loop

**The problem:** The legacy transmitter outputs a current proportional to a measured value (4 mA = 0%, 20 mA = 100%). The MCU needs to read this as a voltage with its ADC.

**Pattern (receiver, loop-powered by external supply):**

```
Loop supply (+24V) ─── 4–20 mA transmitter ──┬── MCU ADC input
                                               │
                                          150Ω (precision)
                                               │
                                              GND (shared)
```

- For a 3.3V MCU, a 150 ohm sense resistor converts 4-20 mA to 0.6-3.0V. The traditional 250 ohm gives 1-5V, which only suits a 5V ADC: a "5V-tolerant" pin does not help, because the ADC tops out at its reference and the tolerance normally doesn't apply in analog mode
- Use a precision resistor (0.1% tolerance, low tempco) -- the resistor's accuracy directly affects measurement accuracy
- Add a TVS diode across the sense resistor to clamp voltage if the loop faults to a higher current
- Add an RC filter (1 kohm + 100 nF) before the ADC input if the loop picks up noise from long cable runs

**For isolated measurement:** Insert an analog isolation amplifier between the sense resistor and the ADC. Match the resistor to its input range: the AMC1200 accepts only ±250 mV, so it needs a shunt of about 10 ohm (40-200 mV), while the ISO124 takes ±10V and works with 250 ohm. Use an isolated DC-DC module powering the loop side. This breaks the ground loop between the MCU and the loop supply.

**Watch for:** A broken wire in a 4-20 mA loop reads 0 mA. The 4 mA "zero" is specifically chosen so that a broken wire (0 mA) is distinguishable from a minimum reading (4 mA). Transmitters that follow NAMUR NE43 also use 3.8-4 mA as a valid under-range reading, so set the fault threshold at about 3.6 mA. Firmware that treats 0 mA as a valid reading instead of a fault will miss broken sensors.

## MCU ↔ Relay Outputs / Contact Closures

**The problem:** Legacy industrial equipment uses relay contacts to indicate status (dry contacts) or drives relay coils at 12–24V. The MCU needs to read contact closures as digital inputs and drive relay coils as digital outputs.

**Reading a contact closure:**

```
MCU 3.3V ─── 10kΩ pull-up ──┬── MCU GPIO (input, no internal pull-up)
                              │
                         Contact ── GND (legacy side)
```

> [!WARNING]
> **Prove that the contact is dry before wiring it up.** Many legacy contacts switch 24V DC or 120V AC from their own circuit, and one terminal can stay live with the relay off. Measure each terminal to ground, AC and DC, with the contact open and closed, and look for other wires on the same terminals.

- The pull-up holds the GPIO high when the contact is open. The contact pulls it low when closed
- If the contact is on a separate ground from the MCU, use an optocoupler instead of a direct connection -- the legacy side drives the opto LED, the MCU reads the phototransistor
- This circuit passes only 0.33 mA. Contacts built for power loads may not break through their surface oxide at such a low current and voltage. If readings are erratic, wet the contact with 12-24V at 5-10 mA through an optocoupler input
- Add hardware debouncing (100 nF cap from GPIO to ground) or debounce in firmware (10-50 ms timer after first edge). Mechanical contacts bounce for 1-20 ms

**Driving a relay coil:**

```
MCU GPIO ── 1kΩ ── NPN base ──┐      Relay coil
                               │         │
                            NPN (2N2222)  │
                               │         │
                              GND    +12V/+24V
                                         │
                              Flyback diode (1N4148)
                              across coil (cathode to +V)
```

- The NPN transistor (or N-channel MOSFET) switches the relay coil. The MCU GPIO drives the base/gate through a series resistor. From 3.3V, 1 kohm gives about 2.6 mA of base current, enough to switch roughly 25 mA fully on. For a 50-150 mA coil, use a MOSFET or a relay driver such as the ULN2003 instead
- The flyback diode is non-negotiable. Without it, the inductive kick when the relay opens will exceed the transistor's voltage rating and potentially couple back into the MCU
- For MOSFET drive: a logic-level MOSFET does not need the base resistor. Choose one with its on-resistance specified at 3.3V gate drive or lower and a drain rating well above the coil supply: 40-60V for a 24V relay. The popular IRLML2502 is rated for only 20V. Gate direct from GPIO (or through a small series resistor for EMI), source to ground, drain to relay coil

## MCU ↔ Unbalanced Audio Input/Output

**The problem:** Legacy audio equipment uses unbalanced (single-ended) connections at line level (~1V RMS, ±1.4V peak) referenced to chassis ground. The MCU's ADC is DC-coupled, unipolar (0 to VDD), and sensitive to overvoltage.

**Audio input to MCU ADC:**

```
Audio source ── AC coupling cap (1µF) ──┬── voltage divider ── MCU ADC
                                         │
                                    bias resistors
                                    (set DC midpoint
                                     at VDD/2)
```

- The coupling capacitor blocks DC offset from the audio source
- A resistive divider from VDD to GND sets the DC bias point at VDD/2 (e.g., two 10 kohm resistors from 3.3V to GND with the midpoint connected to the signal through a 10 kohm resistor)
- The audio signal swings symmetrically around VDD/2. At ±1.4V peak into a 2:1 divider (if needed), the signal stays within 0–3.3V
- Add a series resistor and a Schottky clamp to VDD and GND if overvoltage is possible (legacy mixer with high output levels). A power amplifier output needs a proper divider first: it can swing tens of volts and would burn out a bare clamp. Check that its output has a grounded side, because bridged outputs don't, and grounding one can destroy the amplifier

**MCU DAC/PWM to audio output:**

```
MCU DAC ── series resistor (1kΩ) ── AC coupling cap (10µF) ── output jack
                                                                    │
                                                                   GND
```

- The series resistor sets the output impedance. Legacy inputs are either high impedance (>10 kohm), where 1 kohm loses under 1 dB, or 600 ohm, where 1 kohm loses 8.5 dB. For a 600 ohm input, buffer the signal with an op-amp and a small series resistor
- The coupling capacitor blocks DC. For audio-frequency response down to 20 Hz into a 10 kohm load, the cap needs to be at least 1/(2pi x 20 x 10000) = 0.8 uF -- so 1-10 uF is typical
- If using PWM, add an LC low-pass filter after the series resistor to remove the PWM carrier. Cutoff frequency above 20 kHz, well below the PWM frequency

**Watch for:** Audio grounds between equipment. Connecting the MCU ground to the audio equipment ground may create a ground loop with audible hum. If so, insert an audio isolation transformer (Triad Magnetics TY-250P or similar 600:600 ohm) in the signal path.

## Tips

- **Build and test each interface pattern on a breadboard before committing to a PCB** — a breadboard lets you verify signal levels, measure protection clamping, and confirm the legacy device responds correctly with minimal rework cost
- **Keep the MAX3232 charge pump capacitors close to the IC** and use the values specified in the datasheet — incorrect or distant capacitors cause the charge pump to oscillate or fail to reach the required output voltage

## Caveats

- **Charge-pump drivers have a smaller swing than vintage ones** — a MAX3232 or a typical USB adapter delivers about ±5V, against ±12V from old equipment with ±12V rails. That meets the ±3V receiver threshold, but with less margin on long cables, and it may not run old devices that draw their power from the serial port's control lines
- **The 250 ohm sense resistor in a 4-20 mA loop uses up part of the loop voltage** — the transmitter needs enough voltage to operate, and the sense resistor plus cable resistance subtract from the loop supply. A 24V supply with a 250 ohm resistor at 20 mA drops 5V across the resistor, leaving 19V for the transmitter and cable — usually adequate but can be marginal with long cable runs

## In Practice

- **An MCU that resets or locks up when a relay on the same board switches** likely has insufficient flyback protection or poor ground routing -- check the flyback diode polarity and placement, and monitor the supply rail on a scope during relay switching
- **A 4-20 mA reading that shows 0 mA** indicates a broken wire or dead transmitter, not a zero measurement -- firmware should flag any reading at or below about 3.6 mA as a fault condition
- **Audible hum (50/60 Hz) appearing when the MCU ground connects to legacy audio equipment** indicates a ground loop -- an isolation transformer in the audio path or a USB isolator on the digital side breaks the loop
