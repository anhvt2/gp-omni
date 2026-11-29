# Lifting lug

[FEM case index](../../README.md#cases) · [Case source](../../lifting_lug.py) · [View settings](view.json)

The welded base of the steel lug is fixed. A 40 kN inclined pin load is represented by
cosine bearing traction over half of the hole.

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `thickness_mm` | Continuous | mm | 8 | 16 | 25 |
| `outer_radius_mm` | Continuous | mm | 22 | 32 | 45 |
| `hole_height_mm` | Continuous | mm | 50 | 65 | 90 |
| `base_width_mm` | Continuous | mm | 50 | 80 | 110 |

### Objective and constraints

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Mass (minimize)** | 0.73021 kg | — |
| Design stress percentile | 150.5 MPa | ≤ 170 MPa |
| Bearing deflection | 0.041774 mm | ≤ 0.05 mm |

The reference design is feasible. A candidate is feasible if the solve succeeds
and all listed limits are met. A failed solve or a violated limit is infeasible.

### Mesh fidelity

Gmsh targets a maximum tetrahedron edge length of 4.5 mm at `--mesh-scale 1.0`
and 3.15 mm at `--mesh-scale 0.7`. Curvature sizing targets 24 elements
per full circle at either scale. The solve uses quadratic tetrahedra.
See the [mesh settings](../../README.md#mesh-fidelity) for the refinement command.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for Lifting lug](mesh_3d.png)](mesh_3d.png) | [![Bearing-load von Mises stress (MPa) for Lifting lug](solution_3d.png)](solution_3d.png) |

The reference mesh contains 7,141 tetrahedra. The plotted stresses are
element averages. The design constraint uses a volume-weighted stress percentile.

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery lifting_lug
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/lifting_lug/figures/`.
