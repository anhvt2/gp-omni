# Butterfly valve in a water line

[CFD case index](../../README.md#internal-and-process-flows) · [Verification results](../../verification.md#internal-and-process-flows) · [Case source](__init__.py) · [View settings](view.json)

A generated pipe, angled disc and seat form a three-dimensional water valve. Opening, disc
thickness and seat height change pressure loss and the force on the disc.

**Solver** `simpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `opening_deg` | Continuous | ° | 35 | 55 | 80 |
| `disc_thickness_m` | Continuous | m | 0.003 | 0.005 | 0.007 |
| `seat_height_m` | Continuous | m | 0.0012 | 0.0025 | 0.004 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `pressure_loss_pa` | 1148.34 Pa | — |
| Constraint | `flow_force_n` | 2.40708 N | ≤ 2.8885 N (20% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 0.006 m background cell size at `smoke`
and 0.003 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Butterfly valve in a water line](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Butterfly valve in a water line](solution_3d.png)](solution_3d.png) |

The full-domain solution uses a cutaway to expose the field inside the mesh.

### Valve disc mesh

[![Isometric view of the butterfly disc wall mesh](body_mesh_3d.png)](body_mesh_3d.png)

The pipe hides the disc in the full-domain view. This close-up shows the `disc` patch from the
OpenFOAM mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial water_valve mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `z = 0 m` plane. The results show point data for `U` at
iteration 200. The center plane through the pipe shows acceleration and recirculation around the
restriction.

`checkMesh` reported 26,275 cells and maximum non-orthogonality of 60.34°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `walls`, `disc` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py water_valve
```

The workflow writes to `runs/cfd_gallery/water_valve/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
