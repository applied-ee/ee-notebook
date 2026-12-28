# Before and After: First Person Removed

67 changes on 41 pages, taken from git (`66a2e3a` to `7651745`). Pages with an unsafe finding come first. Only the sentences that changed are shown; […] marks text left out. Tick a page once you have checked it.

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

### 1. Switching Regulators

**Before**

> What we care about here is ripple, transient response, EMI, layout, and loop stability — all analog concerns.

**After**

> What matters here is ripple, transient response, EMI, layout, and loop stability — all analog concerns.

## Watchdogs & Recovery

- [ ] Checked · [`content/docs/embedded/embedded-reality/watchdogs-and-recovery.md`](../../content/docs/embedded/embedded-reality/watchdogs-and-recovery.md)

**Why**

- **Unsafe:** "Pull resistors and normally-open relays make outputs safe whatever the CPU does" → Only while the pin is floating or unpowered. A hung CPU goes on driving the pin. It takes a watchdog and a separate interlock. Stopping a motor is also not always safe, for example with a raised load *(Reasoning)*
- **Unsafe:** "A crashed MCU cannot leave the heater on." The pin can freeze high, an SSR usually fails shorted, and contacts weld. A heater needs its own thermal cutout

### 1. The Watchdog Concept

**Before**

> I typically start with a 1-2 second timeout and adjust based on the worst-case execution time of the main loop.

**After**

> A timeout of 1-2 seconds is a reasonable starting point for many systems. Adjust it based on the worst-case execution time of the main loop.

### 2. Watchdog Placement

**Before**

> This is the most common mistake I see in watchdog implementation: kicking it from the wrong place.

**After**

> A common mistake is kicking it from the wrong place.

### 3. Over-the-Air Updates and Bootloaders

**Before**

> I have seen projects where the bootloader was more complex than the application -- and sure enough, a bootloader bug eventually bricked devices in the field.

**After**

> A bootloader that is more complex than the application is a warning sign, because a bug in it can brick devices in the field.

## Automotive Electrical Reality (12V Is Not 12V)

- [ ] Checked · [`content/docs/measurement/safety-high-energy/automotive-power-domain.md`](../../content/docs/measurement/safety-high-energy/automotive-power-domain.md)

**Why**

- **Unsafe:** "Put the fuse at the connector or the vehicle fuse box" → A fuse at the device end leaves the feed wire unprotected against a short to chassis *([ABYC E-11 excerpts, 11.10.1.1.1](https://stroboflash.com/searaydocs_public/Electrical%20-%20Battery%20-%20Charging/Blue%20Sea/2010_ABYCexcerpts.pdf): within 7 in of the source (marine rule, same physics))*
- **Wrong:** "Unidirectional TVS ahead of the reverse protection; reverse polarity is "blocked"" → The TVS conducts forward and shorts the reversed battery through the fuse *([TI LM74700-Q1, 10.1.1.3](https://www.ti.com/document-viewer/lit/html/SNOSD17G/GUID-289C3604-723B-4C0E-83EF-113386470530) uses a bidirectional TVS that must survive reverse battery)*
- **Wrong:** "5–10 J covers a real load dump" → About 24–76 J for unsuppressed pulses clamped at 36 V *(Calculation; pulse values from [MCC AN0005](https://solutions.mccsemi.com/hubfs/AN0005%20Load%20Dump%20Part%201%20PDF%20June%202026_v002.pdf))*
- **Misleading:** "18 V standoff TVS" → Conducts during a 24 V jump start, which the page never mentions *([TI LM74700-Q1, 10.1.1.3](https://www.ti.com/document-viewer/lit/html/SNOSD17G/GUID-289C3604-723B-4C0E-83EF-113386470530): breakdown must exceed 24 V jump start and 35 V suppressed load dump)*
- **Imprecise:** "Suppressed load dump is about 40 V per ISO 7637-2; faults reach 80 V" → 35 V, and now in ISO 16750-2; the same page says over 100 V *([TI LM74700-Q1, 10.1.1.3](https://www.ti.com/document-viewer/lit/html/SNOSD17G/GUID-289C3604-723B-4C0E-83EF-113386470530); [MCC AN0005](https://solutions.mccsemi.com/hubfs/AN0005%20Load%20Dump%20Part%201%20PDF%20June%202026_v002.pdf))*

### 1. Standard Protection Topology

**Before**

> by my calculation, 24–76 joules at a 36V clamp for pulses of 79–101V, which needs a dedicated load-dump part.

**After**

> roughly 24–76 joules (calculated, not from a datasheet) at a 36V clamp for pulses of 79–101V, which needs a dedicated load-dump part.

## Post-Mortems & Lessons Learned

- [ ] Checked · [`content/docs/debugging/post-mortems.md`](../../content/docs/debugging/post-mortems.md)

**Why**

- **Wrong:** "An AMS1117 needs 0.1–0.5 Ω of output capacitor ESR" → The datasheet gives no such range. The owner confirmed that the example is invented, so it now uses an LM1117, which needs at least 10 µF and 0.3–22 Ω *([TI LM1117](https://www.ti.com/lit/ds/symlink/lm1117.pdf))*
- **Wrong:** "A bad output capacitor "always" shows as a low voltage" → Oscillation can also read high, or look normal on a DMM *(Reasoning)*

### 1. "What to Check First Next Time"

**Before**

> A personal checklist built from experience. Start with the universal items and add entries as post-mortems accumulate.

**After**

> A starter checklist of common items. Add entries as post-mortems accumulate.

## Cost-Reduction Passes

- [ ] Checked · [`content/docs/design-development/design-for-manufacturing/cost-reduction-passes.md`](../../content/docs/design-development/design-for-manufacturing/cost-reduction-passes.md)

**Why**

- **Wrong:** "Drop I2C pull-ups when the chip has internal ones" → Internal pull-ups are about 40 kΩ (25 to 55), too weak for I2C at normal speeds *(ST datasheets opened in the Embedded session)*
- **Wrong:** "A TVS is redundant on a rail clamped by a regulator" → A linear or buck regulator does not clamp. It cannot absorb a surge pushed into its output *(Reasoning)*

### 1. The First Pass: Remove Unnecessary Components

**Before**

> what happens if I remove it?

**After**

> what happens without it?

## Functional vs Non-Functional Requirements

- [ ] Checked · [`content/docs/design-development/ideation-and-requirements/functional-vs-non-functional-requirements.md`](../../content/docs/design-development/ideation-and-requirements/functional-vs-non-functional-requirements.md)

**Why**

- **Wrong:** "15 mA continuous kills a CR2032 in days" → In about 15 hours at best: 225 mAh / 15 mA. A coin cell cannot really supply 15 mA either *(Calculated)*

### 1. Where Most Designs Fail

**Before**

> I've noticed a pattern:

**After**

> A familiar pattern:

## Availability vs Ideal Specs

- [ ] Checked · [`content/docs/design-development/part-selection-and-sourcing/availability-vs-ideal-specs.md`](../../content/docs/design-development/part-selection-and-sourcing/availability-vs-ideal-specs.md)

**Why**

- **Wrong:** "Bandwidth can be compromised if the design operates "well below the signal frequency"" → Reversed: if the signal is well below the part's bandwidth *(Reasoning)*

### 1. Examples

**Before**

> ## Real-World Examples

**After**

> ## Examples
>
> These are invented examples, to show how the tradeoffs play out.

## Mechanical Constraints

- [ ] Checked · [`content/docs/design-development/pcb-layout-and-physical-integration/mechanical-constraints.md`](../../content/docs/design-development/pcb-layout-and-physical-integration/mechanical-constraints.md)

**Why**

- **Wrong:** "A 100 mm board grows 0.14 mm over 10 °C" → 0.014 mm: 100 mm × 14 ppm × 10. It takes 100 °C to reach 0.14 mm *(Calculated)*

### 1. Height Restrictions

**Before**

> I've learned to maintain a "height map" — even a rough sketch showing which areas of the board have height restrictions — and to check it against the enclosure model before finalizing component placement.

**After**

> It helps to maintain a "height map" — even a rough sketch showing which areas of the board have height restrictions — and to check it against the enclosure model before finalizing component placement.

## Stackups & Materials

- [ ] Checked · [`content/docs/design-development/pcb-layout-and-physical-integration/stackups-and-materials.md`](../../content/docs/design-development/pcb-layout-and-physical-integration/stackups-and-materials.md)

**Why**

- **Wrong:** "Inner copper is thinner because it is cooler and needs less cross-section" → Outer layers gain copper when the vias are plated. Inner layers have no direct path to air *(Reasoning)*
- **Wrong:** "Back-drilling helps when a via is too deep for its diameter" → Back-drilling removes unused stubs. Larger holes or blind and buried vias solve the depth *(The notebook's own glossary; reasoning)*
- **Misleading:** "Four layers give effective decoupling between the ground and power planes" → A 1 mm core gives only about 25 pF per square inch. Planes 0.1 mm apart are needed; capacitors do the work otherwise *(Calculated)*

### 1. 2-Layer Boards

**Before**

> I've used 2-layer boards successfully for simple sensor breakouts, LED drivers, and low-speed microcontroller projects.

**After**

> Two-layer boards suit simple sensor breakouts, LED drivers, and low-speed microcontroller projects.

## Signal Naming & Documentation Discipline

- [ ] Checked · [`content/docs/design-development/schematic-design/signal-naming-and-documentation.md`](../../content/docs/design-development/schematic-design/signal-naming-and-documentation.md)

**Why**

- **Wrong:** "KiCad, Altium and Eagle store schematics as text" → Altium's native files are binary by default. Eagle support ended on 7 June 2026 *([Wikipedia, Altium Designer](https://en.wikipedia.org/wiki/Altium_Designer), [Wikipedia, EAGLE](https://en.wikipedia.org/wiki/EAGLE_(program)))*

### 1. Why Naming Conventions Matter

**Before**

> I've opened schematics I designed six months earlier and been unable to determine what certain signals were for, because I used vague names like `CTRL` or `SIG_IN` that made sense in the moment but carried no lasting meaning.

**After**

> Vague names like `CTRL` or `SIG_IN` make sense in the moment but carry no lasting meaning, so six months later even the original designer may not be able to tell what a signal was for.

### 2. Naming Convention Patterns

**Before**

> Here are the patterns I've settled on after trying several approaches:

**After**

> These patterns work together:

### 3. The TX/RX Ambiguity

**Before**

> I use the MCU's perspective since it's typically the "center" of the design:

**After**

> The MCU's perspective is a natural choice, since it's typically the "center" of the design:

## Partitioning Analog, Digital, Power & RF

- [ ] Checked · [`content/docs/design-development/system-architecture/partitioning.md`](../../content/docs/design-development/system-architecture/partitioning.md)

**Why**

- **Wrong:** The switching loop to keep small is said to include the inductor. Same as on *Switching Regulators*
- **Misleading:** "A 50 ohm line that varies by 10% creates reflections that degrade the signal" → 10% gives about 26 dB return loss, good enough for most uses, as *Controlled-Impedance Traces* says *(Calculated: reflection 0.048)*
- **Misleading:** "Routing a 2.4 GHz signal across the board will not work" → A 50 ohm line over solid ground works. It costs some loss and invites coupling, so shorter is better *(Reasoning)*

### 1. Electrical Partitioning Strategies

**Before**

> Some principles I've found reliable:

**After**

> Some widely used principles:

## CAN & LIN

- [ ] Checked · [`content/docs/embedded/communication-interfaces/can-and-lin.md`](../../content/docs/embedded/communication-interfaces/can-and-lin.md)

**Why**

- **Wrong:** "LIN at 20 kbps is roughly 1000 times slower than CAN at its maximum" → 50 times slower than 1 Mbps, or 400 times slower than an 8 Mbps data phase *(Calculated)*
- **Wrong:** "The MCP2003 and MCP2004 contain a voltage regulator and can run from the bus pull-up" → They only have a pin that switches an external regulator, and they are supplied from the battery *([MCP2003/4 datasheet](https://ww1.microchip.com/downloads/en/DeviceDoc/20002230G.pdf))*
- **Wrong:** "The MCP2562 is CAN FD capable" → It is rated to 1 Mb/s. The FD part is the MCP2562FD *([MCP2561/2](https://ww1.microchip.com/downloads/en/DeviceDoc/20005167C.pdf) and [MCP2561/2FD](https://ww1.microchip.com/downloads/en/DeviceDoc/20005284A.pdf) datasheets)*
- **Wrong:** "The TJA1443 and TJA1463 wake on a specific CAN message" → That is partial networking, found in the TJA1145A, TJA1445 and TJA1465. The TJA1443 has an ordinary sleep mode *(Search summary only, pages not opened: NXP product pages)*
- **Misleading:** "A dominant state held for a set time is a selective wake-up" → Any traffic causes that wake-up, in every node. Selective wake-up needs a transceiver that decodes the message *(Reasoning)*
- **Imprecise:** "Up to 16 slaves; LIN 2.2A is the current version" → 16 nodes in all, so 15 slaves. The standard is now ISO 17987 *(MCP2003/4 datasheet; [Wikipedia, LIN](https://en.wikipedia.org/wiki/Local_Interconnect_Network))*
- **Imprecise:** "Bus-off comes when the error count passes 255; classic nodes that see FD frames head for bus-off" → Only the transmit counter causes bus-off. Classic nodes go error-passive, and it is the FD sender whose frames they destroy that heads for bus-off *([Wikipedia, CAN bus](https://en.wikipedia.org/wiki/CAN_bus); Reasoning)*

### 1. Error Handling

**Before**

> CAN includes sophisticated built-in error management that I find genuinely impressive compared to other embedded buses.

**After**

> CAN includes sophisticated built-in error management, more than most other embedded buses offer.

### 2. CAN in Practice

**Before**

> I am not going deep on any of these protocols here — each one is its own rabbit hole.

**After**

> These protocols are not covered in depth here, because each one is a large topic of its own.

### 3. MCU Connection: UART Plus Transceiver

**Before**

> Here is something I found initially surprising: most MCUs do not have a dedicated LIN peripheral.

**After**

> It may be surprising that most MCUs do not have a dedicated LIN peripheral.

## USB

- [ ] Checked · [`content/docs/embedded/communication-interfaces/usb.md`](../../content/docs/embedded/communication-interfaces/usb.md)

**Why**

- **Wrong:** "The STM32H7 has an integrated high-speed PHY" → The STM32H743 needs an external one. The STM32F723 family has it built in *([ST AN4879](https://www.st.com/resource/en/application_note/an4879-introduction-to-usb-hardware-and-pcb-guidelines-using-stm32-mcus-stmicroelectronics.pdf), [STM32H743 datasheet](https://www.st.com/resource/en/datasheet/stm32h743vi.pdf))*
- **Wrong:** "USB Audio Class 2 needs a driver on Windows" → Windows has shipped one since Windows 10 release 1703 *([Microsoft](https://learn.microsoft.com/windows-hardware/drivers/audio/usb-2-0-audio-drivers))*
- **Wrong:** "A composite device with CDC sets the device class to 0x00" → CDC groups two interfaces, so it needs an association descriptor and class 0xEF, 0x02, 0x01, or Windows does not group them *([Microsoft](https://learn.microsoft.com/windows-hardware/drivers/usbcon/usb-interface-association-descriptor))*
- **Imprecise:** "USB PD goes to 20 V" → To 48 V with extended power range, as *Power Source Selection* says *(*Power Source Selection*)*
- **Imprecise:** "Suspend matters because hosts disconnect devices that ignore it" → The rule behind it is a current limit of 2.5 mA from VBUS *(Search summary only, pages not opened: NXP AN5385, USB suspend current ECN)*

### 1. USB Roles: Device vs Host

**Before**

> I have not personally done much with host-mode USB on MCUs. The few times I have seen it used, it was for reading USB mass storage devices (flash drives) in data logging applications. It works, but the host stack consumes significant RAM and flash, and debugging is harder because the developer is now responsible for both sides of the protocol.

**After**

> A typical use of host mode on an MCU is reading USB mass storage devices (flash drives) in data logging applications. The host stack consumes significant RAM and flash, and debugging is harder because the developer is now responsible for both sides of the protocol.

### 2. Transfer Types

**Before**

> I have not implemented isochronous transfers myself yet, but from what I have read, the interaction between the USB frame timing and the audio sample clock is the tricky part.

**After**

> The interaction between the USB frame timing and the audio sample clock is a particular difficulty, because the two run from different clocks.

### 3. Device Classes

**Before**

> I have not built a UAC device yet, but it is on my list — it seems like the natural next step for audio DSP projects.

**After**

> *(nothing)*

### 4. Device Classes

**Before**

> I have used CDC + MSC composite devices for data loggers where both a serial debug console and the ability to read log files as a mass storage device are needed.

**After**

> A CDC + MSC composite device suits a data logger that needs both a serial debug console and log files readable as a mass storage device.

### 5. USB Stacks and Libraries

**Before**

> If I were starting a new USB project today, I would use TinyUSB unless there was a specific reason not to.

**After**

> It is a sensible default for a new USB project unless there is a specific reason to use something else.

### 6. USB Stacks and Libraries

**Before**

> One thing I have learned: read the USB stack's examples first, then modify them for the target use case. Starting from a working CDC example and adapting it is dramatically faster than trying to configure a USB stack from scratch based on the API documentation.

**After**

> Read the USB stack's examples first, then modify them for the target use case. Starting from a working CDC example and adapting it is usually faster than trying to configure a USB stack from scratch based on the API documentation.

## Faults & Exceptions

- [ ] Checked · [`content/docs/embedded/embedded-reality/faults-and-exceptions.md`](../../content/docs/embedded/embedded-reality/faults-and-exceptions.md)

**Why**

- **Wrong:** "In lockup the CPU holds the reset line active" → It stops executing until a reset, an NMI or a debugger halt. A watchdog also ends it *([Arm Cortex-M4 user guide](https://documentation-service.arm.com/static/5f2ac76d60a93e65927bbdc5))*
- **Wrong:** "A DMA access to a bad address triggers a BusFault" → The DMA controller sets its own error flag. The CPU takes no fault. The glossary has it too *(Reasoning)*
- **Wrong:** "Without the MPU configured, MemManage never fires" → Running code from an execute-never region fires it, with or without an MPU *([Arm Cortex-M4 user guide](https://documentation-service.arm.com/static/5f2ac76d60a93e65927bbdc5))*
- **Misleading:** "A peripheral with its clock off gives a bus error on most MCUs" → It depends on the vendor. On STM32, reads give zero and writes are ignored, as *Startup & Initialization* says *([ST RM0008](https://www.st.com/resource/en/reference_manual/rm0008-stm32f101xx-stm32f102xx-stm32f103xx-stm32f105xx-and-stm32f107xx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf))*
- **Misleading:** "Writes to flash fault" → Not everywhere. The STM32F4 sets an error flag in the flash controller *([ST RM0090](https://www.st.com/resource/en/reference_manual/dm00031020.pdf))*
- **Imprecise:** "M3 and above allow unaligned access; M7 has 16 MPU regions; DISDEFWRT makes faults precise" → LDM, STM, LDRD and STRD always fault. M7 has 8 or 16. The bit is called DISDEFWBUF, and this is the M3 and M4 manual *([Arm Cortex-M4 user guide](https://documentation-service.arm.com/static/5f2ac76d60a93e65927bbdc5); [Wikipedia, ARM Cortex-M](https://en.wikipedia.org/wiki/ARM_Cortex-M))*

### 1. UsageFault

**Before**

> I always enable this trap; a silent zero from a divide-by-zero masks bugs

**After**

> Enabling this trap is worthwhile, because a silent zero from a divide-by-zero masks bugs

## Power-Up & Reset

- [ ] Checked · [`content/docs/embedded/embedded-reality/power-up-and-reset.md`](../../content/docs/embedded/embedded-reality/power-up-and-reset.md)

**Why**

- **Wrong:** "The delay after power-on reset is a few to tens of microseconds" → 0.5–3 ms on the STM32F4 and 1–4.5 ms on the F1 *([STM32F407](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf) and [STM32F103](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf) datasheets)*
- **Misleading:** "The usual power-up order is VDD, then VDDIO, then VDDA" → It varies. The STM32F0 needs VDDA first, and never below VDD *([STM32F051 datasheet](https://www.st.com/resource/en/datasheet/stm32f051c8.pdf))*
- **Misleading:** First-person claims of measurements that were not made: a USB cable shifting an antenna, supply ramps and startup times, and interrupt jitter
- **Imprecise:** "Reset threshold hysteresis is 100–200 mV" → 40 mV for power-on reset and 100 mV for brownout on STM32 *([STM32F407 datasheet](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf))*

### 1. Brownout Detection

**Before**

> I have seen a system without BOD enabled corrupt its own configuration data during a power sag -- it took weeks to trace.

**After**

> A system without BOD enabled can corrupt its own configuration data during a power sag, and the cause is hard to trace afterward.

### 2. The First Few Microseconds

**Before**

> I keep a mental note:

**After**

> The rule to remember:

## Cortex-M Interrupts and the NVIC

- [ ] Checked · [`content/docs/embedded/firmware-structure/cortex-m-interrupts.md`](../../content/docs/embedded/firmware-structure/cortex-m-interrupts.md)

**Why**

- **Wrong:** "Load-multiple and divide instructions hold up an interrupt" → On M3 the processor interrupts or abandons them, to keep latency low *([Arm Cortex-M3 reference manual](https://documentation-service.arm.com/static/5e8e107f88295d1e18d34714))*
- **Misleading:** "Priority has 3 or 4 bits, with grouping, and latency is 12 cycles" → True for M3 and M4. M0 and M0+ have four levels, no grouping, and take 15–16 cycles *([Arm Cortex-M0+ user guide](https://documentation-service.arm.com/static/5f04abc8dbdee951c1cdc9f7); [Wikipedia, ARM Cortex-M](https://en.wikipedia.org/wiki/ARM_Cortex-M))*
- **Misleading:** First-person claims of measurements that were not made: a USB cable shifting an antenna, supply ramps and startup times, and interrupt jitter

### 1. Priority Levels and Grouping

**Before**

> I am still building intuition for how to assign priorities in practice.

**After**

> Assigning priorities takes judgment.

### 2. BASEPRI

**Before**

> I have not used `BASEPRI` extensively yet, but it seems like the right approach for systems with both hard-real-time and background interrupts.

**After**

> `BASEPRI` is a good fit for systems with both hard-real-time and background interrupts.

## Interrupts

- [ ] Checked · [`content/docs/embedded/firmware-structure/interrupts.md`](../../content/docs/embedded/firmware-structure/interrupts.md)

**Why**

- **Wrong:** "The example processes the data and then clears the flag" → A byte that arrives in between is lost, the very race that *Concurrency* describes. The buffer index also runs past the end *(Reasoning)*
- **Wrong:** "`volatile` prevents compiler reordering. Also on *Concurrency & Shared Resources*" → Only among volatile accesses. Ordinary ones, such as filling a buffer, can still move across the flag *([GCC manual, Volatiles](https://gcc.gnu.org/onlinedocs/gcc/Volatiles.html))*
- **Imprecise:** "Clear the interrupt flag before returning; wrap shared access in disable and enable" → Clear it early, because a late write can cause a second entry. A plain enable also turns interrupts on for a caller that had them off *(Search summary only, pages not opened: Keil support article 3928; Reasoning)*

### 1. ISR Design Rules

**Before**

> Practical rules I have collected (and am still learning to apply consistently):

**After**

> Practical rules:

## Startup & Initialization

- [ ] Checked · [`content/docs/embedded/firmware-structure/startup-and-initialization.md`](../../content/docs/embedded/firmware-structure/startup-and-initialization.md)

**Why**

- **Wrong:** "A bad initial stack pointer faults before the reset handler runs, and must point to the top of SRAM" → The handler starts, and the first push faults. Any valid aligned address will do. Bit 0 of the reset vector must be 1, which the page leaves out *([Arm Cortex-M4 user guide](https://documentation-service.arm.com/static/5f2ac76d60a93e65927bbdc5); Reasoning)*
- **Imprecise:** "C++ static constructors run in unspecified order" → Only between source files. Within one file they run in order *(Reasoning)*

### 1. The Reset Handler

**Before**

> I have seen systems crash because a static object tried to use a peripheral that had not been initialized yet — the fix was to move the initialization into `main()`.

**After**

> A system can also crash because a static object tries to use a peripheral that has not been initialized yet. The fix is to move that initialization into `main()`.

## State Machines & Event Loops

- [ ] Checked · [`content/docs/embedded/firmware-structure/state-machines-and-event-loops.md`](../../content/docs/embedded/firmware-structure/state-machines-and-event-loops.md)

**Why**

- **Wrong:** "The switch example waits for a transmission that nothing starts" → It needs the call that the table version has *(Reasoning)*
- **Misleading:** "`-Wswitch` warns about unhandled states, and always include a default case" → A default case turns that warning off. `-Wswitch-enum` keeps it *([GCC manual, warnings](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html))*
- **Misleading:** "An event queue with 32-bit indices needs no locking" → Only with a single producer. Two interrupts at different priorities can corrupt it *(Reasoning)*
- **Imprecise:** "Erasing internal flash takes milliseconds" → A 128 KB sector on the STM32F4 takes 1–2 seconds, up to 4 *([STM32F407 datasheet](https://www.st.com/resource/en/datasheet/stm32f407vg.pdf))*

### 1. Why Explicit State Machines

**Before**

> I have spent hours tracing through firmware that had no state machine — just layers of conditionals — trying to reconstruct what state the system was actually in when it failed.

**After**

> In firmware with no state machine, only layers of conditionals, it is hard to reconstruct what state the system was actually in when it failed.

### 2. Cooperative Scheduling

**Before**

> I have found cooperative schedulers useful for organizing firmware with several periodic activities at different rates — reading sensors at 100 Hz, updating a display at 10 Hz, checking input at 50 Hz.

**After**

> Cooperative schedulers are useful for organizing firmware with several periodic activities at different rates — reading sensors at 100 Hz, updating a display at 10 Hz, checking input at 50 Hz.

## Determinism & Timing

- [ ] Checked · [`content/docs/embedded/real-time-concepts/determinism-and-timing.md`](../../content/docs/embedded/real-time-concepts/determinism-and-timing.md)

**Why**

- **Wrong:** "RapiTime is a static analysis tool" → It is a hybrid of measurement and static analysis *([Rapita](https://www.rapitasystems.com/products/rapitime))*
- **Misleading:** "±1 µs of audio jitter is significant" → It is ruinous at the converter: 44 dB SNR at 1 kHz. Buffered I2S hides ISR jitter from the DAC *(Calculation)*
- **Imprecise:** "Worst jitter is the sum of higher-priority ISRs" → Each can fire more than once, and masked interrupts add blocking time *(Reasoning)*

### 1. Determinism & Timing

**Before**

> The distinction matters because most of what we learn about software emphasizes average performance, throughput, and optimization for the common case.

**After**

> The distinction matters because most teaching about software emphasizes average performance, throughput, and optimization for the common case.

## Build Systems & Toolchains

- [ ] Checked · [`content/docs/embedded/toolchains-and-debugging/build-systems-and-toolchains.md`](../../content/docs/embedded/toolchains-and-debugging/build-systems-and-toolchains.md)

**Why**

- **Wrong:** "A bug that disappears at `-O2` is almost certainly a missing `volatile`" → One that appears at `-O2`, as the page says further down *(Reasoning)*
- **Wrong:** "The map file ends with total memory use and a list of symbols by size; bloaty reads map files" → It has neither. `--print-memory-usage` and `nm --size-sort` give them, and bloaty reads the ELF *([GNU ld manual](https://sourceware.org/binutils/docs/ld/Options.html), [bloaty](https://github.com/google/bloaty))*
- **Misleading:** "Forgetting `-mthumb` produces code that faults" → Only if `-mcpu` is missing too. GCC knows that Cortex-M is Thumb-only *([GCC source](https://github.com/gcc-mirror/gcc/blob/master/gcc/common/config/arm/arm-common.cc))*

### 1. Cross-Compilation

**Before**

> Installing the toolchain is usually straightforward (package managers, ARM's downloads, or bundled with an IDE), but version mismatches between the compiler, newlib (the embedded C library), and the project's expected ABI can produce linker errors that are genuinely baffling. I keep the toolchain version pinned per project for this reason.

**After**

> Installing the toolchain is usually straightforward (package managers, ARM's downloads, or bundled with an IDE), but version mismatches between the compiler, newlib (the embedded C library), and the project's expected ABI can produce linker errors that are hard to interpret. Pinning the toolchain version per project avoids this.

### 2. Compiler Flags That Matter

**Before**

> These are the ones I find myself reaching for repeatedly on Cortex-M projects:

**After**

> These are the most useful ones on Cortex-M projects:

### 3. Compiler Flags That Matter

**Before**

> I treat warnings as errors (`-Werror`) in CI builds.

**After**

> Treating warnings as errors (`-Werror`) in CI builds keeps them from piling up.

### 4. Map Files

**Before**

> I check the map file periodically even when the build succeeds, to catch memory usage trends before they become emergencies.

**After**

> Check the map file periodically even when the build succeeds, to catch memory usage trends before they become emergencies.

## Debug Interfaces

- [ ] Checked · [`content/docs/embedded/toolchains-and-debugging/debug-interfaces.md`](../../content/docs/embedded/toolchains-and-debugging/debug-interfaces.md)

**Why**

- **Wrong:** "Many boards use a smaller 2x5 1.27 mm header instead of the 10-pin Cortex Debug Connector" → They are the same connector. The larger, older one has 20 pins at 2.54 mm *([Arm, Cortex-M debug connectors](https://documentation-service.arm.com/static/5fce6c49e167456a35b36af1))*
- **Wrong:** "RTT needs a J-Link or a CMSIS-DAP probe that supports it" → OpenOCD does RTT itself, so other probes work, ST-Link included *([OpenOCD manual](https://openocd.org/doc/html/General-Commands.html))*
- **Misleading:** "Extra breakpoints in flash come from remapping to SRAM" → Probes such as J-Link do it by rewriting the flash, without a limit on number *([SEGGER](https://www.segger.com/products/debug-probes/j-link/technology/flash-breakpoints/))*
- **Misleading:** "Firmware that will not run has exceeded the breakpoint limit earlier" → What stops it is a breakpoint left set in the debug unit *(Search summary only, pages not opened: ST and Nordic forum reports)*
- **Imprecise:** "A watchpoint halts at the exact instruction; matching a value is less common" → It halts just after, so the culprit is an instruction or more back. The M3 can match a value, in one comparator *([Arm Cortex-M3 reference manual](https://documentation-service.arm.com/static/5e8e107f88295d1e18d34714); Search summary only, pages not opened: Arm forum)*

### 1. Debug Probes

**Before**

> I started with the ST-Link on a Nucleo board and did not feel limited for months.

**After**

> The ST-Link built into a Nucleo board is enough to start with.

### 2. Watchpoints

**Before**

> I have spent hours tracking down a corruption bug that a watchpoint found in seconds.

**After**

> A watchpoint can find in seconds what that audit takes hours to find.

## Observability

- [ ] Checked · [`content/docs/embedded/toolchains-and-debugging/observability.md`](../../content/docs/embedded/toolchains-and-debugging/observability.md)

**Why**

- **Wrong:** "One 50-character line per pass uses nearly half of a 1 ms loop" → It takes 4.3 ms, over four times the whole loop *(Calculated)*
- **Wrong:** "0x40021800 is the RCC register, probably with its clock off" → On the STM32F4 it is GPIOG. The RCC needs no clock enable, and STM32 does not fault for this *([ST RM0090](https://www.st.com/resource/en/reference_manual/dm00031020.pdf))*
- **Misleading:** "Cortex-M includes the ITM" → It is optional on M3, and M0 and M0+ have none. SWO carries no ETM trace, though the glossary says so *([Arm Cortex-M3 reference manual](https://documentation-service.arm.com/static/5e8e107f88295d1e18d34714); Reasoning)*

### 1. GPIO Toggling

**Before**

> I keep a couple of header pins broken out on every prototype board specifically for this purpose.

**After**

> It is worth breaking out a couple of header pins on every prototype board for this purpose.

## Ground Planes & Counterpoise

- [ ] Checked · [`content/docs/radio-rf/antennas/ground-planes-and-counterpoise.md`](../../content/docs/radio-rf/antennas/ground-planes-and-counterpoise.md)

**Why**

- **Wrong:** "40 × 30 mm is about a credit card; losing 3–6 dB is half to a quarter of the power" → A card is 85 × 54 mm. 3–6 dB is half to three quarters lost *(Calculated)*
- **Misleading:** First-person claims of measurements that were not made: a USB cable shifting an antenna, supply ramps and startup times, and interrupt jitter

### 1. Ground Planes & Counterpoise

**Before**

> The concept of "ground" in antenna work is one of the most misunderstood topics I've encountered.

**After**

> The concept of "ground" in antenna work is easy to misunderstand.

## Antenna Tuning Experiments

- [ ] Checked · [`content/docs/radio-rf/practical-rf-projects/antenna-tuning-experiments.md`](../../content/docs/radio-rf/practical-rf-projects/antenna-tuning-experiments.md)

**Why**

- **Wrong:** "The dipole resonates at 152 MHz until trimmed" → Trimming raises the frequency, so it starts low, at 139.5 MHz as in the page's own table *(Reasoning)*
- **Wrong:** "A 73 Ω dipole shows over 20 dB return loss; 38 + j5 Ω shows 11" → 14.6 and 16.6 dB. Several other values did not match their impedances *(Calculated)*
- **Wrong:** "Impedance peaks at half a wavelength above ground" → At about a third of a wavelength, near 98 Ω over a perfect ground *(Calculated from the image antenna)*
- **Wrong:** "25.7 cm is a 292 MHz monopole, "about half that" for 2 m" → About double: 49 cm *(Calculated)*
- **Wrong:** "A 15 cm monopole at 146 MHz is 60% of full size, −j150 Ω, tuned by 0.16 µH" → 15 cm is 30%. 60% is 31 cm, about −j270 Ω and 0.29 µH *(Calculated)*
- **Wrong:** "Trimming moves the point clockwise" → Counterclockwise. Removing inductive reactance is like lowering the frequency *(Reasoning)*
- **Wrong:** Three tables of invented results shown as real: "Experimental data", "Actual (First Build)", and a commercial antenna comparison. Confirmed on 2026-12-28 that nothing in the notebook has been measured yet. The height table is now calculated, and the other two are labeled as examples
- **Imprecise:** "Start at 53 cm per leg for 146 MHz" → That is nearly 9% long. 51 cm is 5% long and gives the 139.5 MHz in the table *(Calculated)*

### 1. What to Expect vs What Actually Happens

**Before**

> The gap between theory and practice in antenna work is consistently larger than expected.

**After**

> The gap between theory and practice in antenna work can be large.

## SDR-Based Experiments

- [ ] Checked · [`content/docs/radio-rf/practical-rf-projects/sdr-based-experiments.md`](../../content/docs/radio-rf/practical-rf-projects/sdr-based-experiments.md)

**Why**

- **Wrong:** "Receive NOAA APT images" → Shut down in 2025 *([NOAA](https://ospo.noaa.gov/operations/poes/status.html), [Wikipedia, APT](https://en.wikipedia.org/wiki/Automatic_picture_transmission))*
- **Wrong:** "A 14-bit Airspy" → 12-bit *([Airspy R2](https://airspy.com/airspy-r2/))*
- **Misleading:** Describe their pages as "actual RF builds", "real before-and-after data", and "discovered through experiments"
- **Imprecise:** "Dropped samples show as vertical gaps; US FM uses even channels" → Horizontal, since time runs down the waterfall. US stations use odd tenths *(Reasoning)*

### 1. Weather Satellite Image Reception

**Before**

> Receiving an image of the local geographic region from a satellite 850 km above using $25 of equipment is genuinely thrilling and deeply motivating for further RF learning.

**After**

> Receiving an image of the local geographic region from a satellite 850 km above using $25 of equipment makes a good motivation for further RF learning.

## RF Capacitors & Inductors

- [ ] Checked · [`content/docs/radio-rf/rf-components/rf-capacitors-and-inductors.md`](../../content/docs/radio-rf/rf-components/rf-capacitors-and-inductors.md)

**Why**

- **Wrong:** "Capacitor SRF table" → 2 to 10 times too high for most entries. 100 nF at 100–250 MHz needs 4–25 pH of ESL *([AVX, Parasitic Inductance of MLCCs](https://kyocera-avx.com/docs/techinfo/CeramicCapacitors/parasitc.pdf): 870 pH (0603), 1050 pH (0805); calculation)*
- **Wrong:** "Q of 100 loses 1% per cycle" → 6.3%. The definition is missing a factor of 2π *(Definition of Q)*

### 1. Typical SRF Values by Package Size

**Before**

> I calculated these from SRF = 1 / (2 * pi * sqrt(ESL * C)). […] The lower ends and the smaller packages are my estimates.

**After**

> These are calculated from SRF = 1 / (2 * pi * sqrt(ESL * C)). […] The lower ends and the smaller packages are estimates.

## Design Constraints of Earlier Eras

- [ ] Checked · [`content/docs/retro-legacy/design-constraints-of-earlier-eras/_index.md`](../../content/docs/retro-legacy/design-constraints-of-earlier-eras/_index.md)

**Why**

- **Wrong:** "Before the uA741 of 1968, op-amps were discrete or modular" → Monolithic op-amps came first: uA702 (1963), uA709 (1965), LM101 (1967). The 741 needed no external compensation *([Wikipedia, Operational amplifier](https://en.wikipedia.org/wiki/Operational_amplifier))*
- **Wrong:** "A 40-component discrete circuit has a lower parts count than one with 5 ICs" → It has more parts on the board. It has fewer *transistors* *(Reasoning)*

### 1. How Constraints Shaped Design Patterns

**Before**

> **Analog over digital** — Functions that we'd implement digitally today were done in analog because the digital parts didn't exist or cost too much.

**After**

> **Analog over digital** — Functions that would be implemented digitally today were done in analog because the digital parts didn't exist or cost too much.

## Single-Transistor Class A

- [ ] Checked · [`content/docs/audio-signal/power-amp-evolution/single-transistor-class-a.md`](../../content/docs/audio-signal/power-amp-evolution/single-transistor-class-a.md)

**Why**

- **Misleading:** "Real resistive-load stages reach 20–25%" → 25% needs the speaker as the collector load, with DC in it. Capacitor-coupled, the ceiling is 8.6% *(Calculation)*

### 1. The Engineering Pressure

**Before**

> can we build an amplifier where the output transistor isn't wasting power during the parts of the signal cycle when it isn't needed?

**After**

> can an amplifier be built where the output transistor isn't wasting power during the parts of the signal cycle when it isn't needed?

## Architecture Documentation

- [ ] Checked · [`content/docs/design-development/system-architecture/architecture-documentation.md`](../../content/docs/design-development/system-architecture/architecture-documentation.md)

**Why**

- **Misleading:** ""1.7 V dropout" for a TLV1117-33 fed from 5 V USB" → 1.7 V is the input-output difference. Dropout is about 1.1 V on the older chip, which leaves little when USB sags toward 4.4 V *([TI TLV1117 datasheet](https://www.ti.com/lit/ds/symlink/tlv1117.pdf))*

### 1. Documentation Tools

**Before**

> This is what I use most.

**After**

> *(nothing)*

## Avoiding Accidental Complexity

- [ ] Checked · [`content/docs/design-development/system-architecture/avoiding-accidental-complexity.md`](../../content/docs/design-development/system-architecture/avoiding-accidental-complexity.md)

**Why**

- **Misleading:** "Termination and careful routing are needless on a 1 MHz SPI bus" → Edge rate decides, not clock rate. True for a few centimeters of trace, not for a cable or a fast driver *(Reasoning)*

### 1. Feature Creep During Design

**Before**

> - "We should support OTA firmware updates." (So we don't have to visit each sensor.)

**After**

> - "We should support OTA firmware updates." (To avoid visiting each sensor.)

## Measuring Antennas Without a Lab

- [ ] Checked · [`content/docs/radio-rf/antennas/measuring-antennas.md`](../../content/docs/radio-rf/antennas/measuring-antennas.md)

**Why**

- **Misleading:** "The far field of a 146 MHz dipole starts at 1 m" → 2D²/λ is not enough for small antennas. It must also be several wavelengths, so 6 m or more *(Reasoning)*

### 1. Measuring Antennas Without a Lab

**Before**

> Most of us don't have that.

**After**

> Few home benches have any of that.

## Parametric Search Pitfalls

- [ ] Checked · [`content/docs/design-development/part-selection-and-sourcing/parametric-search-pitfalls.md`](../../content/docs/design-development/part-selection-and-sourcing/parametric-search-pitfalls.md)

**Why**

- **Imprecise:** "A regulator handles less current because of "the higher dropout voltage"" → Because of the larger input-output difference. Dropout is a property of the part *(Reasoning)*

### 1. Datasheet Specs vs Database Values

**Before**

> I've seen designers make part selections entirely from parametric search results without opening a single datasheet.

**After**

> It is possible to select a part entirely from parametric search results without opening a single datasheet.

### 2. Cross-Referencing Multiple Distributors

**Before**

> These are useful for initial availability checks, but I always verify availability directly at the distributor before placing an order — aggregator data can be delayed by hours or days.

**After**

> These are useful for initial availability checks, but verify availability directly at the distributor before placing an order — aggregator data can be delayed by hours or days.

## Concurrency & Shared Resources

- [ ] Checked · [`content/docs/embedded/real-time-concepts/concurrency-and-shared-resources.md`](../../content/docs/embedded/real-time-concepts/concurrency-and-shared-resources.md)

**Why**

- **Imprecise:** "STREX fails if an interrupt touched the same variable" → It fails after any interrupt, whatever that touched *([Arm Cortex-M4 user guide](https://documentation-service.arm.com/static/5f2ac76d60a93e65927bbdc5))*

### 1. Volatile

**Before**

> I see this confusion regularly, and it leads to subtle bugs.

**After**

> Confusing the two leads to subtle bugs.

### 2. Semaphores

**Before**

> FreeRTOS documentation explicitly warns against this, but I have seen it in production code.

**After**

> FreeRTOS documentation explicitly warns against this.

## What an Antenna Actually Does

- [ ] Checked · [`content/docs/radio-rf/antennas/what-an-antenna-actually-does.md`](../../content/docs/radio-rf/antennas/what-an-antenna-actually-does.md)

**Why**

- **Imprecise:** "A 7 MHz dipole has an aperture of 218 m²" → About 240 *(Calculated)*

### 1. The Isotropic Radiator and dBi

**Before**

> When we say a dipole has 2.15 dBi gain, we mean it radiates 2.15 dB more power in its favored direction than an isotropic source fed with the same total power.

**After**

> A dipole gain of 2.15 dBi means that it radiates 2.15 dB more power in its favored direction than an isotropic source fed with the same total power.

## Good Enough Criteria

- [ ] Checked · [`content/docs/design-development/ideation-and-requirements/good-enough-criteria.md`](../../content/docs/design-development/ideation-and-requirements/good-enough-criteria.md)

### 1. Defining "Done" Before Starting

**Before**

> The single most effective practice I've found for avoiding over-engineering is to define what "done" looks like before beginning the design.

**After**

> An effective way to avoid over-engineering is to define what "done" looks like before beginning the design.

## Problem Definition vs Solution Bias

- [ ] Checked · [`content/docs/design-development/ideation-and-requirements/problem-definition-vs-solution-bias.md`](../../content/docs/design-development/ideation-and-requirements/problem-definition-vs-solution-bias.md)

### 1. Examples of Requirement Failures

**Before**

> ## Real Examples of Requirement Failures

**After**

> ## Examples of Requirement Failures

### 2. Examples of Requirement Failures

**Before**

> A few patterns I've seen or experienced where poor problem definition led to wasted effort:

**After**

> Three invented examples of how poor problem definition leads to wasted effort:

## What Assumptions Broke

- [ ] Checked · [`content/docs/design-development/project-retrospectives/what-assumptions-broke.md`](../../content/docs/design-development/project-retrospectives/what-assumptions-broke.md)

### 1. Identifying Broken Assumptions

**Before**

> what would I have done differently if I'd known the truth from the beginning?

**After**

> what would have been done differently if the truth had been known from the beginning?

## Reference Designs: How to Use Them Safely

- [ ] Checked · [`content/docs/design-development/schematic-design/reference-designs.md`](../../content/docs/design-development/schematic-design/reference-designs.md)

### 1. Starting Points, Not Finished Products

**Before**

> I've seen projects where a reference design was copied verbatim into a production schematic with zero modifications. Sometimes it works. More often, there are subtle mismatches: the reference design assumed a 4-layer board but the product uses 2 layers, the reference assumed a bench supply but the product has a noisy switching regulator upstream, or the reference design's layout was optimized for a form factor completely different from the product.

**After**

> Copying a reference design verbatim into a production schematic sometimes works, but subtle mismatches are easy to miss: the reference design may assume a 4-layer board when the product uses 2 layers, it may assume a bench supply when the product has a noisy switching regulator upstream, or its layout may be optimized for a form factor completely different from the product.

### 2. The Copy-Paste Trap

**Before**

> I've caught myself copying a reference design's output filter capacitor value without checking whether the capacitor I selected (different manufacturer, different dielectric) has the same ESR characteristics that the original design required for stability. The schematic looked identical, but the circuit behavior was different because the component's parasitic properties had changed.

**After**

> One example is copying a reference design's output filter capacitor value without checking whether the selected capacitor (different manufacturer, different dielectric) has the same ESR characteristics that the original design required for stability. The schematic looks identical, but the circuit can behave differently because the component's parasitic properties have changed.

## Translating Blocks into Schematics

- [ ] Checked · [`content/docs/design-development/schematic-design/translating-blocks-into-schematics.md`](../../content/docs/design-development/schematic-design/translating-blocks-into-schematics.md)

### 1. From Blocks to Sheets

**Before**

> For most projects I've worked on, organizing by function works well:

**After**

> Organizing by function suits most projects:

### 2. Hierarchical vs Flat Schematics

**Before**

> My current approach:

**After**

> A workable default:

### 3. Net Naming and Bus Conventions

**Before**

> `nRESET`, `nCS`, `nIRQ` (I prefer the `n` prefix, but some teams use `_B` suffix or an overbar).

**After**

> `nRESET`, `nCS`, `nIRQ` (an `n` prefix here; some teams use a `_B` suffix or an overbar).

### 4. Net Naming and Bus Conventions

**Before**

> One naming trap I've fallen into:

**After**

> One naming trap:

### 5. Common Mistakes

**Before**

> Even experienced designers make organizational errors that cause problems downstream. A few I've encountered or learned about the hard way:

**After**

> Organizational errors in a schematic cause problems downstream. A few to watch for:

## Block Diagrams as Thinking Tools

- [ ] Checked · [`content/docs/design-development/system-architecture/block-diagrams-as-thinking-tools.md`](../../content/docs/design-development/system-architecture/block-diagrams-as-thinking-tools.md)

### 1. Drawing Conventions

**Before**

> Some conventions I've found useful:

**After**

> Some useful conventions:
