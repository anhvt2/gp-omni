# Lattice-core sandwich beam

[FEM case index](../../README.md#cases) · [Case source](../../lattice_beam.py) · [View settings](view.json)

The aluminum beam has five pyramidal strut cells between two face sheets. The root is
clamped and the free end carries a 100 N downward load. The field shows displacement
magnitude on the undeformed geometry.

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `strut_diameter_mm` | Continuous | mm | 1.2 | 2.2 | 3.5 |
| `core_height_mm` | Continuous | mm | 6 | 10 | 16 |
| `bottom_face_mm` | Continuous | mm | 0.6 | 1.2 | 2.5 |
| `top_face_mm` | Continuous | mm | 0.6 | 1.2 | 2.5 |

### Objective and constraints

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Mass (minimize)** | 0.015588 kg | — |
| Tip deflection | 0.52736 mm | ≤ 0.6 mm |
| Design stress percentile | 55.044 MPa | ≤ 70 MPa |
| First natural frequency | 1094.9 Hz | ≥ 950 Hz |

The reference design is feasible. A candidate is feasible if the solve succeeds
and all listed limits are met. A failed solve or a violated limit is infeasible.

### Mesh fidelity

Gmsh targets a maximum tetrahedron edge length of 2.5 mm at `--mesh-scale 1.0`
and 1.75 mm at `--mesh-scale 0.7`. Curvature sizing targets 8 elements
per full circle at either scale. The solve uses quadratic tetrahedra.
See the [mesh settings](../../README.md#mesh-fidelity) for the refinement command.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for Lattice-core sandwich beam](mesh_3d.png)](mesh_3d.png) | [![Tip-load displacement (mm) for Lattice-core sandwich beam](solution_3d.png)](solution_3d.png) |

The reference mesh contains 22,926 tetrahedra.

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery lattice_beam
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/lattice_beam/figures/`.
