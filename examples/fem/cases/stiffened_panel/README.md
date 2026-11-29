# Rib-stiffened panel

[FEM case index](../../README.md#cases) · [Case source](../../stiffened_panel.py) · [View settings](view.json)

A 2 kPa pressure load acts on the flat face of the edge-clamped aluminum panel. The field
shows displacement magnitude on the undeformed panel and ribs.

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `skin_mm` | Continuous | mm | 0.8 | 1.5 | 3 |
| `rib_height_mm` | Continuous | mm | 4 | 12 | 25 |
| `rib_thickness_mm` | Continuous | mm | 1 | 2 | 4 |
| `rib_spacing_mm` | Continuous | mm | 30 | 55 | 80 |

### Objective and constraints

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Mass (minimize)** | 0.31389 kg | — |
| First natural frequency | 1025.4 Hz | ≥ 900 Hz |
| Pressure deflection | 0.012447 mm | ≤ 0.015 mm |

The reference design is feasible. A candidate is feasible if the solve succeeds
and all listed limits are met. A failed solve or a violated limit is infeasible.

### Mesh fidelity

Gmsh targets a maximum tetrahedron edge length of 7 mm at `--mesh-scale 1.0`
and 4.9 mm at `--mesh-scale 0.7`. Curvature sizing targets 12 elements
per full circle at either scale. The solve uses quadratic tetrahedra.
See the [mesh settings](../../README.md#mesh-fidelity) for the refinement command.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for Rib-stiffened panel](mesh_3d.png)](mesh_3d.png) | [![Pressure-load displacement (mm) for Rib-stiffened panel](solution_3d.png)](solution_3d.png) |

The reference mesh contains 11,719 tetrahedra.

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery stiffened_panel
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/stiffened_panel/figures/`.
