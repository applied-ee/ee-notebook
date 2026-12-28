---
title: "What Can Kill an MCU?"
weight: 20
review:
  status: in-progress
  method: [source-checked, calculated]
  notes: "Model-led first pass. Safety content: still needs approval by a working engineer."
  date: "2026-12-28"
---

# What Can Kill an MCU?

Modern CMOS microcontrollers are fragile compared to the legacy systems they connect to. The following conditions destroy I/O pins or create latent damage.

## Overvoltage on Any Pin

Most CMOS inputs have ESD clamp diodes to VDD and VSS. (5V-tolerant pins usually have no clamp to VDD: they simply fail above their rated voltage.) If a signal exceeds VDD + 0.3V (or goes below VSS - 0.3V), the clamp diode forward-biases and injects current into the supply rail. If the current exceeds the clamp diode's rating (typically 1-10 mA), the diode fails or heats the die locally.

**How it happens at the interface:** An RS-232 signal at +12V drives directly into a 3.3V MCU pin. A 24V industrial signal connected through a voltage divider where the divider was omitted and the signal connected directly. A legacy system with a pull-up to 5V connected to a 3.3V MCU that is not 5V-tolerant.

## Negative Voltage on Any Pin

Worse than overvoltage. A negative voltage forward-biases the substrate diode from the pin to VSS, injecting current into the substrate. This can trigger latch-up -- a parasitic SCR that creates a low-impedance path from VDD to VSS, drawing excessive current that destroys the chip unless power is removed in milliseconds.

**How it happens at the interface:** RS-232 negative swings (-3V to -15V). Inductive kick from a relay coil or motor. A legacy signal that swings below ground as part of its normal operation (bipolar signals, AC-coupled signals). Ground offset between systems -- if the legacy system's ground is 2V below the MCU's ground, a 0V signal from the legacy system appears as -2V to the MCU.

## Ground Offset

If the two systems do not share a common ground, or if the shared ground has significant impedance, the "ground" potential of the legacy system may differ from the MCU's ground by hundreds of millivolts to volts. Every signal from the legacy system appears shifted by this offset when measured by the MCU.

**What it damages:** If the offset is large enough that legacy signals go below the MCU's VSS, negative voltage appears on the input pins (see above). Even if it does not cause direct damage, the offset shifts all signal levels and can push nominally-valid signals outside the MCU's input thresholds.

## Inductive Kick

Any inductive load (relay coil, solenoid, motor) produces a voltage spike when current is interrupted. If the MCU is driving the load (through a transistor or MOSFET) and the flyback protection fails or is absent, the spike appears at the drain/collector and can couple into the MCU through parasitic capacitance, through the ground plane, or directly if the layout is poor.

**How it happens at the interface:** MCU drives a relay through an N-channel MOSFET. The flyback diode is absent, wrong polarity, or placed too far from the coil. The relay's inductive kick drives the drain up until the MOSFET avalanches at its breakdown voltage. Repeated avalanche can destroy the MOSFET, and the fast edge couples into the MCU. With a high-voltage switch or a bare contact, the spike can reach hundreds of volts.

## Backfeeding Through I/O Pins

When the MCU is unpowered but an external signal is applied to an I/O pin, current flows through the pin's ESD clamp diode into the VDD rail. This partially powers the MCU through an unintended path — some internal circuits power up, others do not, and the resulting state can cause latch-up or permanent damage.

**How it happens at the interface:** The legacy system is powered on before the MCU. A cable is connected while the MCU is off. The MCU's supply is disabled by a regulator enable signal, but signals from the legacy system are still present on the I/O pins.

**Prevention:** Add series resistors on I/O pins, sized to keep the backfeed current below the clamp diode's rating (3.3-10 kohm for 12V signals). Alternatively, use interface circuits with their own supply enable that tri-state outputs when the MCU is unpowered.

## Tips

- **Add a series resistor (3.3-10 kohm) on every MCU pin that connects to a legacy system** as a default practice — this limits clamp diode current during overvoltage, limits backfeed current when the MCU is unpowered, and costs essentially nothing in performance for signals under 100 kHz. Check the value: -12V through 1 kohm is still 11.7 mA, more than twice the 5 mA that many pins allow. On 5V-tolerant pins, add an external clamp as well
- **Check the MCU datasheet for absolute maximum ratings on each pin** — some pins (like ADC inputs or USB D+/D-) have lower tolerances than general-purpose I/O, and a "5V-tolerant" label on a GPIO does not necessarily extend to every pin on the chip

## Caveats

- **"5V-tolerant" pins are only tolerant when the MCU is powered** — the limit usually moves with the supply. On the [STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf) it is VDD + 4.0V, so 5V is allowed at VDD = 3.3V but exceeds the 4V limit when the MCU is off. Ordinary pins are worse off: their clamp diode conducts at a few tenths of a volt and backfeeds the unpowered rail
- **Latch-up from negative voltage or overvoltage may not destroy the MCU immediately** — it can cause high current draw, erratic behavior, or partial function loss that looks like a firmware bug. If an MCU starts behaving strangely after a wiring error, cycle power immediately and inspect for damage before assuming a software issue

## In Practice

- **An MCU pin that reads the correct voltage with a DMM but does not respond to signal changes** likely has a damaged input buffer from a previous overvoltage event — the pin may still conduct through the clamp diodes but the CMOS input gate is destroyed
- **An MCU that draws significantly more supply current than its datasheet idle figure, even with all peripherals disabled,** has likely suffered latch-up damage — compare the measured supply current to the datasheet typical value as a quick health check after any wiring incident
