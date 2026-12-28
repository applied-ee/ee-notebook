---
title: "Signal Tracing"
weight: 30
review:
  status: in-progress
  method: [reasoning]
  notes: "Model-led first pass. Safety content: still needs approval by a working engineer."
  date: "2026-12-28"
---

# Signal Tracing

Signal tracing is the core diagnostic technique for analog and mixed-signal legacy equipment. The idea is to follow a signal through the circuit from input to output (or inject a signal and trace forward) until the point where it stops, distorts, or changes character.

> [!WARNING]
> **Check where the scope ground clip is going.** The clip is connected to earth. On [hot-chassis equipment]({{< relref "/docs/retro-legacy/electrical-assumptions" >}}) or the primary side of a switching supply it is a direct short across the mains. On a bridged amplifier output it shorts one half of the amplifier: measure between two channels instead, with no clip attached.

## Audio-Frequency Signal Tracing

For audio equipment (amplifiers, receivers, tape decks):

- Inject a 1 kHz sine wave at the input from a signal generator or function generator
- Use an oscilloscope to follow the signal through each gain stage, coupling network, and output stage
- A simple audio signal tracer (amplifier with a speaker) can substitute for a scope in the field — touch the probe to each stage and listen for the signal. When the signal disappears or distorts, the fault is at or between that stage and the previous one

## RF Signal Injection

For RF equipment (receivers, transmitters, two-way radios):

- On receivers, inject a modulated RF signal at the antenna input at the equipment's operating frequency. On a two-way radio, disable transmit first (unplug the microphone or key line): a single key-up sends the transmitter's power into the signal generator. Test transmitters into a dummy load, sampling the output through an attenuator
- Trace through the RF front end, mixer, IF stages, and detector using a scope or signal tracer
- Alternatively, inject at each stage in reverse order (detector first, then IF, then mixer, then RF) — the stage where injection first fails to produce output is the failing stage

## Half-Split Strategy

For long signal chains or complex boards, the half-split method minimizes the number of measurements:

- Probe the signal path at the midpoint of the circuit
- If the signal is correct at the midpoint, the fault is downstream — probe the midpoint of the remaining downstream section
- If the signal is incorrect at the midpoint, the fault is upstream — probe the midpoint of the upstream section
- Each measurement eliminates half the remaining circuit, reaching the failing stage in about log2(N) steps. This assumes a single fault in a straight chain. Inside a feedback loop every stage looks wrong, so treat the loop as one block or break it

## Tips

- **Use the half-split strategy to narrow the failing stage** before deep-diving into component-level testing — this prevents wasting time measuring good components in a working section of the circuit

## Caveats

- **Loading the circuit with the probe can change the signal** — a 10x scope probe presents ~10 Mohm and ~15 pF, which is negligible for most low-frequency circuits but can detune or load RF stages significantly. If probing changes the symptom, the probe is part of the problem
- **An audio signal tracer will not reveal distortion above the audible range** — harmonic distortion, high-frequency oscillation, and ultrasonic ringing all require a scope to detect. A stage that sounds clean through a tracer may still be oscillating at hundreds of kilohertz

## In Practice

- **An amplifier stage that clips asymmetrically** (one half of the waveform clips before the other) has a shifted bias point — the DC voltage at the collector or drain has moved away from its midpoint, reducing swing in one direction
