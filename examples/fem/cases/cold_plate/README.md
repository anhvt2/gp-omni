# Liquid cold plate

[FEM case index](../../README.md#cases) · [Case source](../../cold_plate.py) · [View settings](view.json)

Two chips supply 60 W and 30 W to the top face. Convection along the two channels
represents a fixed water flow and coolant temperature. The field shows the steady
temperature rise above the coolant reference.

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `channel_diameter_mm` | Continuous | mm | 3 | 5 | 7 |
| `first_channel_y_mm` | Continuous | mm | 10 | 18 | 26 |
| `second_channel_y_mm` | Continuous | mm | 34 | 42 | 52 |
| `depth_fraction` | Continuous | — | 0 | 0.5 | 1 |
| `thickness_mm` | Continuous | mm | 10 | 12 | 16 |

### Objective and constraints

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Maximum temperature rise (minimize)** | 11.46 K | — |
| Pressure drop | 0.55578 kPa | ≤ 1.5 kPa |
| Mass | 0.18415 kg | ≤ 0.2 kg |
| Convected power | 90 W | — |

The reference design is feasible. A candidate is feasible if the solve succeeds
and all listed limits are met. A failed solve or a violated limit is infeasible.

### Mesh fidelity

Gmsh targets a maximum tetrahedron edge length of 3.5 mm at `--mesh-scale 1.0`
and 2.45 mm at `--mesh-scale 0.7`. Curvature sizing targets 12 elements
per full circle at either scale. The solve uses quadratic tetrahedra.
See the [mesh settings](../../README.md#mesh-fidelity) for the refinement command.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for Liquid cold plate](mesh_3d.png)](mesh_3d.png) | [![Temperature rise (K) for Liquid cold plate](solution_3d.png)](solution_3d.png) |

The reference mesh contains 24,017 tetrahedra.

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery cold_plate
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/cold_plate/figures/`.
