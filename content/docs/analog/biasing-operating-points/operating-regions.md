---
title: "Operating Regions"
weight: 20
review:
  status: in-progress
  method: []
  notes: "Model-led first pass. Checked by reasoning only."
  date: "2026-12-28"
---

# Operating Regions

Every active device has distinct operating regions, and the circuit's behavior depends entirely on which region the device is in. Moving between regions — intentionally or accidentally — changes the device from an amplifier to a switch to an open circuit. Understanding region boundaries is essential for both design and debugging.

## BJT Regions Revisited

### Active (Forward Active)

Where amplification happens. The transistor is a current-controlled current source: I_C = beta x I_B.

**Conditions:** V_BE > ~0.6 V (forward biased), V_CE > V_CE(sat) (~0.2-0.3 V for silicon).

**Behavior:** Output current is proportional to input current. The device has high output impedance. Small-signal parameters (g_m, r_pi, r_o) are valid.

### Saturation

The transistor is fully on — acting as a closed switch. Both junctions are forward biased.

**Conditions:** V_CE < V_CE(sat). The collector can't pull enough current to satisfy I_C = beta x I_B because the external circuit limits it.

**Behavior:** V_CE drops to a low, nearly fixed value (0.1-0.3 V). The transistor has low impedance between collector and emitter. Gain is lost. The base is "overdriven" — more base current flows than needed.

**Entering saturation accidentally** is a common amplifier failure mode: the output signal drives the collector voltage down until the transistor saturates, which flattens the **bottom** of the output waveform (for an NPN common-emitter stage).

### Cutoff

The transistor is fully off. Both junctions are reverse biased (or V_BE is below the turn-on threshold).

**Behavior:** No collector current flows (except nanoamps of leakage). The transistor is an open circuit between collector and emitter.

**Entering cutoff accidentally** clips the other half of the waveform, the **top** — the output goes to VCC (or the collector supply voltage) and stays there.

## MOSFET Regions Revisited

### Cutoff (Sub-threshold)

V_GS < V_th. The channel doesn't exist. Drain current is effectively zero (sub-threshold leakage only).

### Linear (Triode / Ohmic)

V_GS > V_th, and V_DS < V_GS - V_th. The MOSFET behaves as a voltage-controlled resistor. Drain current depends on both V_GS and V_DS.

This is the "switch on" region for digital and power applications. R_DS(on) is the channel resistance.

### Saturation (Pinch-Off)

V_GS > V_th, and V_DS > V_GS - V_th. The channel is pinched off at the drain end. I_D depends primarily on V_GS, not V_DS.

This is the amplification region. The MOSFET is a voltage-controlled current source.

**Terminology trap:** MOSFET "saturation" and BJT "saturation" are completely different. MOSFET saturation is the high-impedance, constant-current region used for amplification. BJT saturation is the low-impedance, fully-on switch state.

## What Happens When the Device Leaves the Intended Region

### Clipping

The most visible consequence. When a common-emitter stage's output is driven up to the supply rail (BJT enters cutoff) or down toward the emitter (BJT enters saturation), the output waveform is clipped flat. On an oscilloscope, this looks like the top, bottom, or both of the waveform are sliced off.

**Asymmetric clipping** means the Q-point isn't centered — the signal has more room to swing in one direction than the other. This is a biasing problem.

### Distortion Without Obvious Clipping

Even before hard clipping, the device's nonlinearity increases near the region boundaries. The gain isn't constant across the signal swing. In a BJT stage without emitter degeneration it follows the collector current: lowest near cutoff and rising toward saturation, where it suddenly collapses. This creates harmonic distortion (new frequency components that weren't in the input).

### Crossover Distortion

In a push-pull output stage with no bias (Class B), both transistors are off near zero signal. That dead zone cuts a notch in the output waveform. Class AB adds a quiescent current so that both transistors are slightly *on* through the crossover, which removes the dead zone and leaves a much smaller gain change. Too little bias brings the notch back.

### Recovery Time

When a transistor is driven into saturation or cutoff by a transient, it takes time to recover and return to the active region. BJT saturation recovery is limited by stored base charge (storage time). This delay can cause missed signal transitions, pulse width distortion, and timing errors.

## How to Verify the Operating Region

At the bench:

- **Measure V_CE (BJT) or V_DS (MOSFET)** — If V_CE < 0.3 V, the BJT is likely saturated. If V_DS is very low, the MOSFET is in the linear region
- **Measure V_BE or V_GS** — Confirms the device is turned on (V_BE > ~0.6 V for BJT, V_GS > V_th for MOSFET)
- **Check the output waveform** — Clipping on an oscilloscope immediately indicates the device is leaving the active region during part of the signal cycle
- **Measure collector/drain current** — Compare to the expected bias current. Significantly higher or lower suggests the wrong operating region

## Tips

- Measure V_CE (BJT) or V_DS (MOSFET) under operating conditions to verify the device is in the intended region
- Design with margin from region boundaries — avoid operating near saturation or cutoff limits
- Always verify bias with an oscilloscope under signal conditions, not just with DC measurements
- For push-pull stages, set quiescent current high enough to minimize crossover distortion

## Caveats

- **Region boundaries are not sharp** — The transition from active to saturation is gradual. Gain starts to drop and distortion increases before the transistor is fully saturated
- **Temperature shifts region boundaries** — V_BE decreases about 2 mV/°C, V_th decreases about 2-5 mV/°C. A circuit at the edge of a region at room temperature may cross into the wrong region at elevated temperature
- **Load changes move the operating point** — In an amplifier, a heavier load reduces the available swing, so a circuit that works with one load may clip with a heavier one. In a switch, a heavier load can demand more current than the base drive supports. That pulls the transistor *out* of saturation, V_CE rises, and it can overheat quickly
- **Transient excursions** — The bias point might be correct on average, but signal peaks can momentarily push the device out of the active region. The DC multimeter shows everything is fine, but the oscilloscope reveals clipping

## In Practice

- In an NPN common-emitter stage, a flat bottom at the output indicates saturation — increase V_CE headroom or reduce gain
- A flat top at the output indicates cutoff — adjust bias toward higher current. (For a PNP stage the two are swapped)
- Asymmetric clipping means the Q-point isn't centered — measure DC voltages and adjust the bias network
- A notch in the output waveform near zero crossing suggests crossover distortion in a push-pull stage — increase quiescent current
