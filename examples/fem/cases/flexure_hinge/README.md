# Elliptical flexure hinge

[FEM case index](../../README.md#cases) · [Case source](../../flexure_hinge.py) · [View settings](view.json)

The aluminum hinge is clamped at one end. The field shows stress under the bending moment
used to measure rotational stiffness. The optimization also checks axial and out-of-plane
stiffness.

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `neck_mm` | Continuous | mm | 0.5 | 1.2 | 2.5 |
| `width_mm` | Continuous | mm | 4 | 10 | 15 |
| `notch_length_mm` | Continuous | mm | 3 | 7 | 12 |
| `height_mm` | Continuous | mm | 8 | 12 | 16 |

`notch_length_mm` is the half-length of the notch along the hinge axis.

### Objective and constraints

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Rotational stiffness (minimize)** | 27.378 N·m/rad | — |
| Design stress percentile | 95.175 MPa | ≤ 110 MPa |
| Axial stiffness | 77.503 N/µm | ≥ 50 N/µm |
| Out-of-plane stiffness | 1348.6 N/mm | ≥ 700 N/mm |

The reference design is feasible. A candidate is feasible if the solve succeeds
and all listed limits are met. A failed solve or a violated limit is infeasible.
For example, increasing only `neck_mm` from 1.2 to 2.5 gives about 132.5 MPa at
the default mesh scale, exceeding the 110 MPa stress limit.

### Mesh fidelity

Gmsh targets a maximum tetrahedron edge length of 2 mm at `--mesh-scale 1.0`
and 1.4 mm at `--mesh-scale 0.7`. Curvature sizing targets 24 elements
per full circle at either scale. The solve uses quadratic tetrahedra.
The notch refinement box targets 0.8 mm at the reference design and
`--mesh-scale 1.0`. Its target length at other designs is
`min(max(neck_mm / 1.5, 0.5), 1.2) × mesh_scale` mm.
At scale 0.7, the reference remains feasible and its rotational stiffness is
about 26.89 N·m/rad, compared with 27.38 N·m/rad at scale 1.0.

See the [mesh settings](../../README.md#mesh-fidelity) for the refinement command.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for Elliptical flexure hinge](mesh_3d.png)](mesh_3d.png) | [![Bending von Mises stress (MPa) for Elliptical flexure hinge](solution_3d.png)](solution_3d.png) |

The reference mesh contains 6,496 tetrahedra. The plotted stresses are
element averages. The design constraint uses a volume-weighted stress percentile.
The design check scales stress to the target rotation.

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery flexure_hinge
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/flexure_hinge/figures/`.
