---
author: Jordan Bar
pubDatetime: 2026-12-16T10:30:00-08:00
draft: false
title: "From OpenSCAD to build123d: Challenging Your Early Tooling Defaults"
tags:
  - hardware
  - cad
  - openscad
  - build123d
description: Why OpenSCAD was the right starting point for AI-assisted parametric CAD—and why challenging those early defaults led to a validated migration workflow for build123d.
---

When I started experimenting with AI-driven parametric CAD, OpenSCAD was the model's first recommendation: one tiny binary, plain text, and zero environment friction. It got me moving fast, but in the era of AI it's important not to blindly accept whatever a model suggests—you still need critical thinking to challenge your tools when friction shows up. Once I hit the limits of OpenSCAD on multi-part assemblies, I built an automated validation workflow to safely move designs over to **[build123d](https://build123d.readthedocs.io/)** (which runs on the OpenCASCADE B-Rep solid kernel).

## What Each Project Taught Me

- **Flat plates & standoffs (<abbr title="Coming soon">`robocar-chassis`</abbr>):** OpenSCAD shines for parametric mounting plates, camera towers, and simple brackets where a few primitives and `difference()` calls do the whole job.
- **Threads & enclosures ([Soldering Microscope Station](/posts/custom-soldering-microscope-station/)):** Still very capable in OpenSCAD once wrapped in headless manifold and cutaway checks, though dialing in printed thread clearances and bevels still takes careful manual tuning.
- **Tighter multi-part assemblies:** This is where mesh and CSG workflows start breaking down. Clearances have to be eyeballed in cutaway PNGs, smooth fillets mean resorting to `hull()`/`minkowski()` hacks, and heavy boolean chains bog down iteration.

## Unborked

- **True B-Rep fillets & chamfers:** Replacing `hull()`/`minkowski()` workarounds with `fillet(edges, radius)` keeps part geometry clean and readable for both humans and coding agents.
- **Deterministic collision & regression tests:** Instead of squinting at cutaway renders, `build123d`'s solid kernel lets `pytest` verify `part_a.intersect(part_b).volume == 0` directly—and lets a migration harness compare bounding boxes and volumes against existing OpenSCAD STLs so nothing breaks during conversion.
- **Native `.step` and `.glb` exports:** Exporting `.glb` straight from `build123d` feeds interactive 3D previews on the blog without an intermediate STL conversion step.

## Links & Takeaways

- **Reference build:** [github.com/ayashjorden/microscope-station-cad](https://github.com/ayashjorden/microscope-station-cad)
- **OpenSCAD vs. `build123d`:** Keep OpenSCAD for flat plates and quick one-off brackets where zero setup wins; reach for `build123d` when assemblies demand true fillets, STEP exports, and collision-tested tolerances.
- **Ship first, then level up your tools:** Use whatever gets version one onto the bench—then keep pushing harder, scouting sharper tools, and upgrading your craft as your builds outgrow your defaults.
