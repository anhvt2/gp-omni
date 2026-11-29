# Intake manifold with exhaust gas recirculation

[CFD case index](../../README.md#internal-and-process-flows) · [Verification results](../../verification.md#internal-and-process-flows) · [Case source](__init__.py) · [View settings](view.json)

A plenum distributes inlet flow and a passive exhaust-gas-recirculation tracer through four
runners. Plenum and runner sizes and tracer inlet position change the outlet mixture.

**Solver** `simpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `plenum_radius_m` | Continuous | m | 0.032 | 0.04 | 0.05 |
| `runner_radius_m` | Continuous | m | 0.015 | 0.018 | 0.022 |
| `egr_position_m` | Continuous | m | -0.08 | -0.05 | -0.025 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `mixture_imbalance` | 0.394108 | — |
| Constraint | `pressure_loss_pa` | 312.349 Pa | ≤ 374.818 Pa (20% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 0.009 m background cell size at `smoke`
and 0.0045 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include steady flow, passive scalar mixing.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Intake manifold with exhaust gas recirculation](mesh_3d.png)](mesh_3d.png) | [![EGR passive scalar across the full domain for Intake manifold with exhaust gas recirculation](solution_3d.png)](solution_3d.png) |

The full-domain solution uses a cutaway to expose the field inside the mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial intake_manifold_egr mesh section](mesh.png) | ![EGR passive scalar at iteration 200](results.png) |

Initial mesh and solved field on the `y = 0 m` plane. The results show point data for `egr` at
iteration 200. The scalar section crosses the plenum and runners. The reported imbalance
compares the tracer carried by the outlets.

`checkMesh` reported 17,868 cells and maximum non-orthogonality of 50.34°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet`, `egr` | `flowRateInletVelocity` | `zeroGradient` |
| `runner_1`, `runner_2`, `runner_3`, `runner_4` | `pressureInletOutletVelocity` | `fixedValue` |
| `walls` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py intake_manifold_egr
```

The workflow writes to `runs/cfd_gallery/intake_manifold_egr/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
