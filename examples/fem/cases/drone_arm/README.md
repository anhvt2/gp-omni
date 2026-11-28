# Hollow tapered drone motor arm

[FEM case index](../../README.md#cases) · [Case source](../../drone_arm.py) · [View settings](view.json)

The hollow aluminum arm is clamped at its root. The field shows stress from a lateral tip
impact. The reference evaluation also checks maneuver thrust deflection and the first
natural frequency with the motor mass on the tip face.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for Hollow tapered drone motor arm](mesh_3d.png)](mesh_3d.png) | [![Side-impact von Mises stress (MPa) for Hollow tapered drone motor arm](solution_3d.png)](solution_3d.png) |

The reference mesh contains 9,391 tetrahedra. The plotted stresses are
element averages. The design constraint uses a volume-weighted stress percentile.

## Design and reference measurements

| Variable | Lower | Reference | Upper |
| --- | ---: | ---: | ---: |
| `root_width_mm` | 16 | 24 | 30 |
| `tip_width_mm` | 14 | 18 | 22 |
| `height_mm` | 10 | 16 | 22 |
| `wall_mm` | 0.8 | 1.5 | 2.5 |
| `hole_ratio` | 0.1 | 0.2 | 0.38 |

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Mass (minimize)** | 0.05971 kg | — |
| Tip deflection | 0.16583 mm | ≤ 0.22 mm |
| Design stress percentile | 42.097 MPa | ≤ 50 MPa |
| First natural frequency | 217.3 Hz | ≥ 200 Hz |

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery drone_arm
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/drone_arm/figures/`.
