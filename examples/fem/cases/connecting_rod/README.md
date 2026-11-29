# I-section connecting rod

[FEM case index](../../README.md#cases) · [Case source](../../connecting_rod.py) · [View settings](view.json)

The big-end bore of the steel rod is fixed. The field shows stress under tensile bearing
traction at the small-end bore. A separate lateral load case contributes to the design
checks.

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `shank_width_mm` | Continuous | mm | 12 | 18 | 24 |
| `flange_mm` | Continuous | mm | 1.5 | 3 | 4 |
| `web_mm` | Continuous | mm | 2 | 4 | 6 |
| `depth_mm` | Continuous | mm | 10 | 16 | 22 |
| `big_radius_mm` | Continuous | mm | 20 | 24 | 28 |
| `small_radius_mm` | Continuous | mm | 13 | 15 | 18 |

### Objective and constraints

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Mass (minimize)** | 0.2962 kg | — |
| Design stress percentile | 206.62 MPa | ≤ 230 MPa |
| Elongation | 0.063304 mm | ≤ 0.07 mm |
| Lateral deflection | 0.4888 mm | ≤ 0.6 mm |

The reference design is feasible. A candidate is feasible if the solve succeeds
and all listed limits are met. A failed solve or a violated limit is infeasible.

### Mesh fidelity

Gmsh targets a maximum tetrahedron edge length of 3.5 mm at `--mesh-scale 1.0`
and 2.45 mm at `--mesh-scale 0.7`. Curvature sizing targets 20 elements
per full circle at either scale. The solve uses quadratic tetrahedra.
See the [mesh settings](../../README.md#mesh-fidelity) for the refinement command.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for I-section connecting rod](mesh_3d.png)](mesh_3d.png) | [![Tension-load von Mises stress (MPa) for I-section connecting rod](solution_3d.png)](solution_3d.png) |

The reference mesh contains 6,626 tetrahedra. The plotted stresses are
element averages. The design constraint uses a volume-weighted stress percentile.
The design check includes stress from the separate lateral load case.

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery connecting_rod
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/connecting_rod/figures/`.
