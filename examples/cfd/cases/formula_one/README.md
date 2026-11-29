# Simplified open-wheel racing car

[CFD case index](../../README.md#external-aerodynamics) · [Verification results](../../verification.md#external-aerodynamics) · [Case source](__init__.py) · [View settings](view.json)

A generated half-model contains front and rear wings, a floor, and fixed wheels on a stationary
ground plane. The objective seeks downforce under a drag constraint.

**Solver** `simpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `front_wing_deg` | Continuous | ° | 2 | 10 | 20 |
| `rear_wing_deg` | Continuous | ° | 5 | 16 | 30 |
| `ride_height_m` | Continuous | m | 0.05 | 0.08 | 0.12 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `downforce_coefficient` | 0.280763 | — |
| Constraint | `drag_coefficient` | 0.87358 | ≤ 1.00462 (15% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 0.4 m background cell size at `smoke`
and 0.2 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include simplified body, static wheels and ground.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Simplified open-wheel racing car](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Simplified open-wheel racing car](solution_3d.png)](solution_3d.png) |
| Solved symmetry half | [![Isometric mesh of the solved symmetry half for Simplified open-wheel racing car](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved symmetry half for Simplified open-wheel racing car](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain reflects the solved half across `y = 0` and joins the two halves along that plane.
The mesh view shows the body walls. The solution shows two sections of the near-body flow.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial formula_one mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `y = 0.17 m` plane. The results show point data for `U` at
iteration 200. The longitudinal slice shows the underbody and wing region. The smoke mesh has a
recorded quality warning.

`checkMesh` reported 69,861 cells and maximum non-orthogonality of 63.72°. It also reported one
failed quality check. See the retained `log.checkMesh`. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet` | `fixedValue` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `left` | `symmetry` | `symmetry` |
| `right`, `top` | `slip` | `zeroGradient` |
| `ground`, `body`, `floor`, `front_wing`, `rear_wing`, `pylon`, `wheels`, `axles` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py formula_one
```

The workflow writes to `runs/cfd_gallery/formula_one/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
