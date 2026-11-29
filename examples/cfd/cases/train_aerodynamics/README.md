# Train car nose shape and yaw

[CFD case index](../../README.md#external-aerodynamics) · [Verification results](../../verification.md#external-aerodynamics) · [Case source](__init__.py) · [View settings](view.json)

A single rounded train car is simulated above a stationary ground plane at a prescribed inlet
speed. Nose length, shape and yaw affect drag under a volume constraint.

**Solver** `simpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `nose_length_m` | Continuous | m | 0.5 | 0.9 | 1.4 |
| `nose_exponent` | Continuous | — | 0.35 | 0.55 | 0.8 |
| `yaw_deg` | Continuous | ° | 0 | 3 | 10 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `drag_coefficient` | 0.288646 | — |
| Constraint | `volume_m3` | 1.15257 m³ | ≥ 1.09494 m³ (5% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 0.22 m background cell size at `smoke`
and 0.11 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include single car, stationary ground.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Train car nose shape and yaw](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Train car nose shape and yaw](solution_3d.png)](solution_3d.png) |

The mesh view shows the body walls. The solution shows two sections of the near-body flow.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial train_aerodynamics mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `y = 0.02 m` plane. The results show point data for `U` at
iteration 200. The near-center longitudinal slice displays the nose, underbody and modeled wake.

`checkMesh` reported 61,342 cells and maximum non-orthogonality of 45.06°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet` | `fixedValue` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `left`, `right`, `top` | `slip` | `zeroGradient` |
| `ground`, `train` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py train_aerodynamics
```

The workflow writes to `runs/cfd_gallery/train_aerodynamics/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
