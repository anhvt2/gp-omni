# Pelton turbine distributor

[CFD case index](../../README.md#internal-and-process-flows) · [Verification results](../../verification.md#internal-and-process-flows) · [Case source](__init__.py) · [View settings](view.json)

A tapered supply pipe feeds three nozzles. Branch angle and radii control the flow split under a
pressure-loss constraint.

**Solver** `simpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `branch_angle_deg` | Continuous | ° | 30 | 45 | 65 |
| `branch_radius_m` | Continuous | m | 0.04 | 0.05 | 0.06 |
| `end_radius_m` | Continuous | m | 0.055 | 0.07 | 0.09 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `nozzle_imbalance` | 0.0122185 | — |
| Constraint | `pressure_loss_pa` | 7084.51 Pa | ≤ 8501.41 Pa (20% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 0.024 m background cell size at `smoke`
and 0.012 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include three nozzles, single phase.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Pelton turbine distributor](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Pelton turbine distributor](solution_3d.png)](solution_3d.png) |

The full-domain solution uses a cutaway to expose the field inside the mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial pelton_distributor mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `z = 0 m` plane. The results show point data for `U` at
iteration 200. The distributor plane shows the branch junctions and nozzle contractions. The
metric compares the three outlet flows.

`checkMesh` reported 11,868 cells and maximum non-orthogonality of 56.80°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `nozzle_1`, `nozzle_2`, `nozzle_3` | `pressureInletOutletVelocity` | `fixedValue` |
| `walls` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py pelton_distributor
```

The workflow writes to `runs/cfd_gallery/pelton_distributor/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
