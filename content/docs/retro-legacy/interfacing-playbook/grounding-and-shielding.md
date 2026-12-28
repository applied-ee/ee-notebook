---
title: "Grounding & Shielding Patterns"
weight: 40
review:
  status: in-progress
  method: [source-checked]
  notes: "Model-led first pass. Safety content: still needs approval by a working engineer."
  date: "2026-12-28"
---

# Grounding & Shielding Patterns

Ground strategy is the most commonly botched aspect of legacy interfacing. Getting this wrong makes everything else noise.

## Single-Point Grounding

Connect the grounds of the legacy and modern systems at exactly one point. All signal returns flow through that single connection. This prevents ground loops by ensuring there is only one path for ground current.

**When it works:** Low frequencies (audio, slow digital), short cable runs, systems where all ground connections are under control.

**When it fails:** High frequencies (above ~1 MHz), where the inductance of the single-point ground wire becomes significant and forces return currents to find other paths (through capacitive coupling, through cable shields, through the mains ground).

## Shield Termination

Cable shields must be connected to something -- the question is where and how:

- **Balanced audio:** Bond the shield to the metal chassis at both ends, right at the connector. This is the AES48 method. Much older equipment ties the shield to signal ground inside instead, and then shield current causes hum. The workaround is to lift the shield at the receiving end, or connect it there through a small capacitor, at the cost of weaker RF protection. See [Balanced vs Unbalanced]({{< relref "/docs/fundamentals/signaling-models/balanced-vs-unbalanced" >}})
- **Unbalanced audio:** The shield is also the signal return, so it must be connected at both ends. Lifting it breaks the circuit. If it hums, use an audio isolation transformer
- **RF and high-frequency digital:** Connect the shield at both ends. At high frequency, the shield must be a low-impedance return path for the signal's return current. Connecting at one end only stops working once the cable is longer than about a tenth of a wavelength, and near a quarter wavelength it is an efficient antenna
- **Mixed (common in legacy systems):** If a cable carries both audio and data signals, bond the shield at both ends and break the ground loop elsewhere (isolation transformer on the audio, differential signaling on the data)

## Chassis Bonding

When the legacy system uses chassis ground as signal reference (common in industrial equipment, older audio gear, and test instruments):

- First prove that the chassis is safe: check that it has a low-resistance path to the earth pin of its plug, and that it is not live. On [hot-chassis equipment]({{< relref "/docs/retro-legacy/electrical-assumptions" >}}) this bond would put mains voltage on the MCU and any PC attached to it
- Bond the modern system's ground to the legacy chassis ground at the interface point
- Keep the bond short and low-impedance (wide braid or strap, not a long wire)
- Do not create additional ground connections elsewhere -- one point of contact between the two ground systems
- If the chassis bond creates unacceptable noise, insert isolation at the signal level instead of attempting to lift the ground. Never disconnect a safety earth to cure hum

## Tips

- **Measure the ground voltage between the two systems with a DMM before connecting any signal wires** — this one measurement, which takes seconds, reveals whether isolation is needed and prevents the most common ground-offset damage
- **When troubleshooting ground noise, disconnect signal cables one at a time while monitoring the noise** — the cable whose removal eliminates the noise identifies which connection is creating the ground loop

## Caveats

- **Ground voltage between systems can drift with load** -- A DMM may show 0V between the grounds at idle, but once the interface is active, 500 mV of offset appears because the interface cable carries return current through a high-impedance path. Measure the ground offset with the interface active and current flowing, not just at idle
- **USB ground is not isolated** -- USB-connected devices share ground with the host PC. If the legacy system has a ground offset relative to the PC, that offset appears across the interface. A USB isolator module (such as one based on the ADUM4160) breaks this connection

## In Practice

- **A 50/60 Hz hum that appears when connecting a USB-powered MCU to chassis-grounded audio equipment** is almost always a ground loop through the mains wiring — inserting a USB isolator or an audio isolation transformer breaks the loop
- **A digital interface that works reliably at short cable lengths but produces data errors at longer runs** often has a ground offset that increases with distance — the additional cable resistance in the ground return raises the offset voltage, pushing signal levels outside the receiver's threshold
