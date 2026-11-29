# Tapered aluminum cantilever

[FEM case index](../../README.md#cases) · [Case source](../../cantilever.py) · [View settings](view.json)

A 600 mm span is clamped at its root and loaded downward by 1 kN at the free end.
The beam has a fixed 45 mm width. The reference height tapers from 60 mm at the
root to 45 mm at the tip.

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `root_height_mm` | Continuous | mm | 45 | 60 | 90 |
| `tip_ratio` (tip height / root height) | Continuous | — | 0.5 | 0.75 | 1.0 |

### Objective and constraints

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Mass (minimize)** | 3.827 kg | — |
| Downward tip deflection | 1.591 mm | ≤ 1.5 mm |

A feasible design has a downward tip deflection of at most 1.5 mm. The reference
design is infeasible because it exceeds that limit. Increasing the root height
to 65 mm at the same tip ratio gives 1.251 mm of deflection and a mass of
4.146 kg, so that design is feasible.

### Mesh fidelity

The campaign and gallery use 24 uniform cubic Hermite beam elements, each 25 mm
long. For a mesh sensitivity check, pass an explicit `elements` count to
`analyze()` in the case module. The campaign CLI fixes the element count at 24.

## Mesh and results

| Beam elements | Downward deflection along the span |
| --- | --- |
| [![Centerline mesh with 24 Hermite elements](mesh_3d.png)](mesh_3d.png) | [![Centerline coloured by downward deflection in mm](solution_3d.png)](solution_3d.png) |

The mesh marks each element endpoint. The field view colours the undeformed
centerline by the sampled deflection.

[![Downward deflection from the clamped root to the tip](profile.png)](profile.png)

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery cantilever
```

The workflow saves editable scenes, a sampled CSV profile and provenance under
`runs/fem_gallery/cantilever/figures/`. See the
[cantilever optimization](../../README.md#tapered-aluminum-cantilever) for campaign commands.
