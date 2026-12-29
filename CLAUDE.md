# EE Notebook — Project Conventions

## Purpose

This is a personal engineer learning notebook — not a blog, tutorial site, or project showcase. Entries record concepts, experiments, procedures, patterns, and gotchas encountered while learning electronics and electrical engineering. The tone is exploratory and honest: notes from learning, not teaching.

## Repository Structure

- **Hugo static site** using the [hugo-book](https://github.com/alex-shpak/hugo-book) theme
- Content lives in `content/docs/` organized into eleven sections
- Built with `make html` (runs `hugo --minify`)
- Local dev server with `make server`

## Section Structure

Content is organized into eleven sections, each a subdirectory of `content/docs/`:

| Weight | Directory | Title |
|--------|-----------|-------|
| 1 | `architecture-abstraction/` | Architecture & Abstraction |
| 2 | `fundamentals/` | Fundamentals |
| 3 | `analog/` | Analog Electronics |
| 4 | `digital/` | Digital Electronics |
| 5 | `embedded/` | Embedded Systems |
| 6 | `audio-signal/` | Audio & Signal Processing |
| 7 | `radio-rf/` | Radio & RF |
| 8 | `retro-legacy/` | Retro & Legacy Systems |
| 9 | `design-development/` | Design & Development |
| 10 | `measurement/` | Measurement & Test |
| 11 | `debugging/` | Debugging, Failure & Repair |

## Adding a New Entry

Most sections use a flat structure — create a markdown file directly inside the section directory:

```
content/docs/fundamentals/ohms-law.md
```

Frontmatter pattern:

```yaml
---
title: "Ohm's Law"
weight: 10
---
```

- **title**: Descriptive name for the entry
- **weight**: Controls ordering within the section; use increments of 10 to leave room for future entries

### Measurement & Test: Nested Structure

The `measurement/` section uses a 3-level structure to organize content by measurement situation rather than by instrument:

| Level | What it answers | Hugo structure |
|-------|----------------|----------------|
| **Level 1** — Use Case | "What am I working on?" | Subdirectory with `_index.md` under `measurement/` |
| **Level 2** — Measurement Intent | "What am I trying to learn?" | Pages (`.md` files) inside each L1 subdirectory |
| **Level 3** — Tool + Settings | "How do I measure this, specifically?" | Sections within L2 pages (not separate files) |

L1 subdirectories use `bookCollapseSection: true` in their `_index.md` frontmatter so they appear as collapsible items in the sidebar.

Example path: `content/docs/measurement/power-rails-supplies/ripple-and-noise.md`

L1 sections (in weight order):

| Weight | Directory | Title |
|--------|-----------|-------|
| 10 | `safety-high-energy/` | Safety & High Energy |
| 20 | `probing-technique/` | Probing & Measurement Technique |
| 30 | `continuity-connections/` | Continuity & Connections |
| 40 | `component-testing/` | Component Testing |
| 50 | `power-rails-supplies/` | Power Rails & Supplies |
| 60 | `signals-waveforms/` | Signals & Waveforms |
| 70 | `time-frequency-spectrum/` | Time, Frequency & Spectrum |
| 80 | `digital-logic-protocols/` | Digital Logic & Protocols |
| 85 | `audio-analog/` | Audio & Analog Circuits |
| 90 | `noise-interference-grounding/` | Noise, Interference & Grounding |
| 100 | `calibration-confidence/` | Calibration & Measurement Confidence |
| 110 | `test-instruments/` | Test Instruments |

## Taxonomy Principle

Organize content by **how engineers reason about behavior in circuits** — not by textbook device classification.

This means:
- Semiconductor devices (diodes, BJTs, MOSFETs, thyristors) live in Fundamentals as behavioral primitives
- Circuit techniques using those devices (amplifiers, biasing, filters) live in their application domains (Analog, Digital, Power)
- "Active vs passive" is not a useful organizing axis — behavior and reasoning patterns are

## Content Conventions

- **Evergreen entries**: Entries get revised and expanded over time; they are not dated posts
- **No chronological structure**: No dates in filenames or frontmatter unless documenting a specific experiment with a date-sensitive result
- **Exploratory tone**: Write as someone learning, not lecturing; include uncertainty, questions, and corrections
- **No first person**: Do not write as "I", "my", "we", or "our". The preface is the only exception. Quoted speech, and page titles phrased as the reader's question ("Is My Instrument Rated for This?"), are fine
- **No claimed authority or invented experience**: Never imply that something was built, seen, or measured unless it was. Label example stories and figures as invented, and calculated values as calculated
- **Practical focus**: Prefer bench experience, real measurements, and working circuits over pure theory
- **Entry types**: Concepts, procedures, experiments, patterns, gotchas — no formal taxonomy required, just pick what fits
- **Closing sections**: Most pages end with three closing sections in order: `## Tips`, `## Caveats`, `## In Practice`. The `architecture-abstraction/` section is the exception — its pages end with `## Tips` and `## Caveats`, and do not have `## In Practice`. Practical observations from Architecture & Abstraction live in the topically appropriate pages in `measurement/`, `embedded/`, and `debugging/` instead.
- **Bold lead-in on every closing-section bullet**: Every bullet in Tips, Caveats, and In Practice must start with a **bold phrase** that captures the key idea, symptom, or situation, followed by the explanation. Format: `- **Bold lead-in phrase** — rest of the bullet`. This applies uniformly to all three section types.

## Math & Formulas (KaTeX)

The hugo-book theme includes KaTeX for rendering math, but it only loads on pages that invoke the shortcode. Any page that uses `$$` or `\(` math delimiters **must** include `{{</* katex */>}}{{</* /katex */>}}` after the frontmatter closing `---` to trigger KaTeX loading.

- **Display math**: Use `$$..$$` on its own line for block equations
- **Inline math**: Use `\(...\)` for math within a sentence (note: single `$` delimiters are NOT supported)
- **Trigger line**: Place `{{</* katex */>}}{{</* /katex */>}}` on the line immediately after frontmatter — it produces no visible output but loads the KaTeX JS/CSS

Prefer KaTeX-rendered math over plain-text formulas (e.g., `$$V = IR$$` rather than `V = IR`) for consistency across the site.

## Glossary & Tooltip System

An automatic glossary tooltip system links terms on every page (except the glossary itself) to their definitions.

**Key files:**
- `data/glossary.json` — single source of truth (term, definition, anchor, aliases)
- `content/docs/glossary.md` — rendered glossary page (weight 100, last sidebar item)
- `static/js/glossary.js` — client-side auto-linking (first occurrence per term per page)
- `static/css/glossary.css` — tooltip styling
- `layouts/partials/docs/inject/body.html` — injects glossary data + JS
- `layouts/partials/docs/inject/head.html` — injects glossary CSS

**Coverage:** 1,211 entries as of February 2026. Remaining sections (Embedded, Audio & Signal, Radio & RF, Design & Development, Measurement, Debugging) may still need term extraction.

**False-positive suppression:** Polysemous terms (words with both EE and non-EE meanings) are handled by two mechanisms. First, entries in `glossary.json` can include a `skipPatterns` array of regex strings — when the surrounding text node matches a skip pattern, that occurrence is skipped but linking continues on later text nodes. Second, content authors can wrap text in `<span class="no-glossary">...</span>` to suppress linking for one-off cases. Text inside SVG drawings and table headers is never linked. Currently "Series", "Node", and "Zero" have skip patterns; add more as needed.

## TODO

- **Fix deprecated `hint` shortcode usage.** Hugo warns: `Hint shortcode is deprecated, use markdown alerts format: '> [!NOTE] ...'`. Migrate all `{{< hint info >}}` / `{{< hint warning >}}` etc. to the markdown alerts syntax.

## Build & Verify

```sh
make html      # Build the site (hugo --minify)
make server    # Local dev server with live reload
make clean     # Remove build artifacts
```
