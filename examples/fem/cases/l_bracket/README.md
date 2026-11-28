# Gusseted L bracket

[FEM case index](../../README.md#cases) · [Case source](../../l_bracket.py) · [View settings](view.json)

The back face of the aluminum bracket is clamped. A 600 N downward load acts on its outer
end. The camera looks up at the underside to expose the gusset.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for Gusseted L bracket](mesh_3d.png)](mesh_3d.png) | [![Tip-load von Mises stress (MPa) for Gusseted L bracket](solution_3d.png)](solution_3d.png) |

The reference mesh contains 11,915 tetrahedra. The plotted stresses are
element averages. The design constraint uses a volume-weighted stress percentile.

## Design and reference measurements

| Variable | Lower | Reference | Upper |
| --- | ---: | ---: | ---: |
| `horizontal_thickness_mm` | 3 | 7 | 10 |
| `vertical_thickness_mm` | 3 | 7 | 10 |
| `gusset_thickness_mm` | 2 | 5 | 10 |
| `gusset_size_mm` | 15 | 35 | 55 |
| `hole_radius_mm` | 3 | 4 | 7 |

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Mass (minimize)** | 0.1476 kg | — |
| Tip deflection | 0.39305 mm | ≤ 0.6 mm |
| Design stress percentile | 61.51 MPa | ≤ 70 MPa |

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery l_bracket
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/l_bracket/figures/`.
