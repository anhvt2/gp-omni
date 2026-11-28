# Elliptical flexure hinge

[FEM case index](../../README.md#cases) · [Case source](../../flexure_hinge.py) · [View settings](view.json)

The aluminum hinge is clamped at one end. The field shows stress under the bending moment
used to measure rotational stiffness. The optimization also checks axial and out-of-plane
stiffness.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for Elliptical flexure hinge](mesh_3d.png)](mesh_3d.png) | [![Bending von Mises stress (MPa) for Elliptical flexure hinge](solution_3d.png)](solution_3d.png) |

The reference mesh contains 6,496 tetrahedra. The plotted stresses are
element averages. The design constraint uses a volume-weighted stress percentile.
The design check scales stress to the target rotation.

## Design and reference measurements

| Variable | Lower | Reference | Upper |
| --- | ---: | ---: | ---: |
| `neck_mm` | 0.5 | 1.2 | 2.5 |
| `width_mm` | 4 | 10 | 15 |
| `notch_length_mm` | 3 | 7 | 12 |
| `height_mm` | 8 | 12 | 16 |

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Rotational stiffness (minimize)** | 27.378 N·m/rad | — |
| Design stress percentile | 95.175 MPa | ≤ 110 MPa |
| Axial stiffness | 77.503 N/µm | ≥ 50 N/µm |
| Out-of-plane stiffness | 1348.6 N/mm | ≥ 700 N/mm |

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery flexure_hinge
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/flexure_hinge/figures/`.
