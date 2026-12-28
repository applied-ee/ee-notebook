---
title: "Thermal & Intermittent Faults"
weight: 40
review:
  status: in-progress
  method: [source-checked]
  notes: "Model-led first pass. Safety content: still needs approval by a working engineer."
  date: "2026-12-28"
---

# Thermal & Intermittent Faults

Faults that appear or disappear with temperature are common in legacy equipment and notoriously difficult to isolate because the board works fine on the bench until it warms up (or cools down).

> [!WARNING]
> **These tests are done with the power on.** Use insulated tools, keep hands off the board, and leave boards with mains or high voltage on them to someone trained for it. Some freeze sprays are [highly flammable](https://en.wikipedia.org/wiki/Freeze_spray): read the can, use only a non-flammable type on powered equipment, ventilate, and wear eye protection and gloves, because the spray causes frostbite.

## Temperature-Dependent Failures

- **Cold spray (freeze spray, component cooler):** Apply to individual components or small board areas to cool them rapidly. If the fault appears or disappears when a specific component is cooled, that component is temperature-sensitive. Work from the most suspect components outward — electrolytic caps, semiconductors in thermal contact with heatsinks, and solder joints near heat sources
- **Heat gun (or hot air rework tool on low setting):** Gently warm a board area to reproduce a fault that only appears after the equipment warms up. Do not overheat — the goal is to bring the component to its failing temperature, not to desolder it

## Intermittent Connections

- **Tap test:** While the circuit is powered and monitored (on a scope, with a meter, or by observing the output), gently tap the board, components, and connectors with an insulated tool. A fault that appears on tap indicates a cracked solder joint, fractured trace, or intermittent connector contact in the area being tapped
- **Flex test:** Gently flex the board with an insulated tool while monitoring. A crack in a trace or solder joint that is invisible under magnification may open when the board flexes

## Monitoring for Intermittent Dropout

- Set the oscilloscope to trigger on an abnormal event (voltage dropout, spike, or edge) and use single-shot or persistence mode to capture the moment the fault occurs
- A chart recorder or data logger on a critical voltage rail can capture slow intermittents that occur over hours — this is impractical with a scope but straightforward with a multimeter in logging mode

## Tips

- **Work on one suspect area at a time with cold spray** — spraying the entire board makes it impossible to identify which component is temperature-sensitive because everything cools at once
- **When monitoring for intermittents, set the scope trigger to capture the fault and walk away** — some intermittents only appear when the equipment is undisturbed and at thermal equilibrium, and hovering over it with a probe changes the thermal environment

## Caveats

- **Cold spray can cause condensation** — rapid cooling below the dew point creates water droplets on the board, which can cause shorts between closely spaced traces. Allow the board to return to room temperature and dry before drawing conclusions from a cold-spray test on a powered board

## In Practice

- **Intermittent audio crackling that follows tapping on the board** traces to a cracked solder joint — the most likely locations are high-thermal-stress components (power transistors, regulators, large resistors) and connector pins
- **A board that works when cold but fails after 15-20 minutes of operation** has a thermally marginal component — systematic application of freeze spray to individual components while monitoring the output will isolate which device is temperature-sensitive
