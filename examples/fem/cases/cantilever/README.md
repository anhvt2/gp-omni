# Tapered aluminum cantilever

[FEM case index](../../README.md#cases) · [Case source](../../cantilever.py) · [View settings](view.json)

A 600 mm span is clamped at its root and loaded downward by 1 kN at the free end.
The beam has a fixed 45 mm width. The reference height tapers from 60 mm at the
root to 45 mm at the tip.

## Mesh and results

| Beam elements | Downward deflection along the span |
| --- | --- |
| [![Centerline mesh with 24 Hermite elements](mesh_3d.png)](mesh_3d.png) | [![Centerline coloured by downward deflection in mm](solution_3d.png)](solution_3d.png) |

The beam model uses 24 one-dimensional Hermite elements. The mesh marks each
element endpoint, and the field view colours the undeformed centerline by the
sampled deflection. The reference weighs 3.827 kg and deflects 1.591 mm at the
tip, above the 1.5 mm design limit.

[![Downward deflection from the clamped root to the tip](profile.png)](profile.png)

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery cantilever
```

The workflow saves editable scenes, a sampled CSV profile and provenance under
`runs/fem_gallery/cantilever/figures/`. See the
[cantilever optimization](../../README.md#tapered-aluminum-cantilever) for bounds and campaign commands.
