# Rib-stiffened panel

[FEM case index](../../README.md#cases) · [Case source](../../stiffened_panel.py) · [View settings](view.json)

A 2 kPa pressure load acts on the flat face of the edge-clamped aluminum panel. The field
shows displacement magnitude on the undeformed panel and ribs.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for Rib-stiffened panel](mesh_3d.png)](mesh_3d.png) | [![Pressure-load displacement (mm) for Rib-stiffened panel](solution_3d.png)](solution_3d.png) |

The reference mesh contains 11,719 tetrahedra.

## Design and reference measurements

| Variable | Lower | Reference | Upper |
| --- | ---: | ---: | ---: |
| `skin_mm` | 0.8 | 1.5 | 3 |
| `rib_height_mm` | 4 | 12 | 25 |
| `rib_thickness_mm` | 1 | 2 | 4 |
| `rib_spacing_mm` | 30 | 55 | 80 |

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Mass (minimize)** | 0.31389 kg | — |
| First natural frequency | 1025.4 Hz | ≥ 900 Hz |
| Pressure deflection | 0.012447 mm | ≤ 0.015 mm |

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery stiffened_panel
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/stiffened_panel/figures/`.
