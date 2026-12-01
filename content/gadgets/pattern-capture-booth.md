---
title: "Pattern Capture Booth"
date: 2026-12-01
author: ""
description: "Planned photo rig that turns seat covers and bare seats into digital sewing patterns, ready to nest on a CNC cutter."
status: "idea"
tags: ["upholstery", "ai", "scanning", "design"]
---

> **Status: idea.** Nothing here is built yet. This is the plan, written down so the build log has a starting point.

## The Problem

Custom auto upholstery spends a lot of time before the first stitch: teardown, measuring, drafting a pattern, laying it out on expensive material. Patterns usually live on cardboard or in someone's head, so the same seat gets redrawn every time.

## The Idea

Capture every piece once, store it as a digital pattern, and reuse it. Two stations that solve different problems:

### Station 1: flat capture (build first)

For teardown covers and panels. An original cover pulled off a seat is a free, factory-correct pattern.

- Flat table with a backlit or high-contrast surface
- One overhead camera on a fixed mount
- Printed scale markers in frame so every photo carries its own measurement
- Output: a clean outline traced to a vector (SVG/DXF), with notches and seam marks annotated by hand

### Station 2: 3D capture (the booth)

For seats with no old cover to work from.

- Ring of cameras, or one camera on a turntable or rail, with diffuse lighting and no glare
- Coded targets (ArUco-style) around the part to lock scale and alignment
- Photogrammetry to a mesh, checked against a tape measure on the first dozen parts so the real error is known

## Mesh to Pattern

1. Cut the surface into pieces where the seams will fall (a sewing decision)
2. Flatten each piece to 2D
3. Apply material rules: stretch factor, foam compression, seam allowance
4. Export DXF/SVG with notches, grain lines, and labels
5. Nest pieces on the sheet or roll, then cut

Flattening compound curves is approximate. Fabric stretch fills the gap, so expect test fits and corrections.

## The Library

Every job is saved as a record: vehicle and part, flat pattern, seam allowances, material, the 3D scan, and the **corrections** made after the first test fit. The corrections are the valuable part, because they are the training signal if a model ever proposes first-draft patterns from scans.

## Build Order

1. Flat capture table and vector trace, on teardown covers
2. Hand-correct, cut, and fit a few jobs; record what changed
3. Phone-based 3D capture with markers, compared against tape
4. The booth hardware, only if the pipeline justifies it
5. A cutter, last (hand-cut printed patterns until then)

## Open Questions

- How close to 1 mm can phone scanning get on a shiny or dark surface?
- How much of a job is pattern-and-cut time? Time a few real jobs before buying anything.
- Leather hides need defect-aware nesting, which is a harder second stage.
