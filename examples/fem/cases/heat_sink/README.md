# Pin-fin heat sink

[FEM case index](../../README.md#cases) · [Case source](../../heat_sink.py) · [View settings](view.json)

A 15 W heat source acts on the underside of the aluminum base. The exposed solid loses heat
through a film coefficient that depends on the pin gap. The field shows the steady
temperature rise above ambient.

## Mesh and results

| Reference mesh | Solved field |
| --- | --- |
| [![Isometric tetrahedral mesh for Pin-fin heat sink](mesh_3d.png)](mesh_3d.png) | [![Temperature rise (K) for Pin-fin heat sink](solution_3d.png)](solution_3d.png) |

The reference mesh contains 17,601 tetrahedra.

## Design and reference measurements

| Variable | Lower | Reference | Upper |
| --- | ---: | ---: | ---: |
| `pin_height_mm` | 8 | 20 | 35 |
| `pin_diameter_mm` | 1.5 | 3 | 4.5 |
| `base_thickness_mm` | 1.5 | 3 | 6 |
| `pitch_mm` | 5 | 7 | 8.5 |

| Metric | Reference | Design limit |
| --- | ---: | ---: |
| **Maximum temperature rise (minimize)** | 55.911 K | — |
| Mass | 0.021756 kg | ≤ 0.025 kg |
| Convected power | 15 W | — |

## Reproduce the views

Use the [FEM gallery setup](../../README.md#mesh-and-solution-gallery), then run from the repository root.

```bash
runs/.venv_engineering/bin/python -m examples.fem.gallery heat_sink
```

The workflow saves editable ParaView scenes and field provenance under
`runs/fem_gallery/heat_sink/figures/`.
