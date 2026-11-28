# Lifting lug

[FEM case index](../../README.md#cases) · [Case source](../../lifting_lug.py) · [View settings](view.json)

The welded base of the steel lug is fixed. A 40 kN inclined pin load is represented by
cosine bearing traction over half of the hole.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for Lifting lug](mesh_3d.png)](mesh_3d.png) | [![Bearing-load von Mises stress (MPa) for Lifting lug](solution_3d.png)](solution_3d.png) |

The reference mesh contains 7,141 tetrahedra. The plotted stresses are
element averages. The design constraint uses a volume-weighted stress percentile.

## Design and reference measurements

| Variable | Lower | Reference | Upper |
| --- | ---: | ---: | ---: |
| `thickness_mm` | 8 | 16 | 25 |
| `outer_radius_mm` | 22 | 32 | 45 |
| `hole_height_mm` | 50 | 65 | 90 |
| `base_width_mm` | 50 | 80 | 110 |

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Mass (minimize)** | 0.73021 kg | — |
| Design stress percentile | 150.5 MPa | ≤ 170 MPa |
| Bearing deflection | 0.041774 mm | ≤ 0.05 mm |

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery lifting_lug
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/lifting_lug/figures/`.
