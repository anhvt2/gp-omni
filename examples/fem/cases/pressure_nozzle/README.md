# Reinforced pressure vessel nozzle

[FEM case index](../../README.md#cases) · [Case source](../../pressure_nozzle.py) · [View settings](view.json)

The model applies 1.5 MPa internal pressure to the vessel shell and nozzle bore, with
equivalent closed-end thrust on the cut ends. The solver uses symmetry planes at `x = 0`
and `y = 0`.

## Mesh and results

| Domain | Mesh | Solved field |
| --- | --- | --- |
| Reconstructed vessel segment | [![Isometric tetrahedral mesh for Reinforced pressure vessel nozzle](mesh_3d.png)](mesh_3d.png) | [![Pressure-load von Mises stress (MPa) for Reinforced pressure vessel nozzle](solution_3d.png)](solution_3d.png) |
| Computational quarter | [![Isometric mesh of the quarter vessel segment](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Pressure-load von Mises stress (MPa) in the solved quarter](computational_solution_3d.png)](computational_solution_3d.png) |

The solver uses 11,908 tetrahedra. The gallery reflects the saved mesh and field
across both symmetry planes and joins the shared nodes to produce 47,632
tetrahedra. Both field views use the same MPa scale. The plotted stresses are
element averages. The design constraint uses a volume-weighted stress percentile.

## Design and reference measurements

| Variable | Lower | Reference | Upper |
| --- | ---: | ---: | ---: |
| `shell_wall_mm` | 4 | 9 | 14 |
| `nozzle_wall_mm` | 3 | 7 | 12 |
| `pad_width_mm` | 10 | 30 | 60 |
| `pad_thickness_mm` | 1 | 6 | 12 |

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Mass (minimize)** | 36.072 kg | — |
| Design stress percentile | 46.131 MPa | ≤ 50 MPa |
| Shell stress | 22.263 MPa | — |

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery pressure_nozzle
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/pressure_nozzle/figures/`.
