# Idealized upper airway

[CFD case index](../../README.md#internal-and-process-flows) · [Verification results](../../verification.md#internal-and-process-flows) · [Case source](__init__.py) · [View settings](view.json)

Idealized tubes represent a tracheal constriction and a bifurcation into two bronchi. The model
uses steady prescribed inhalation with pressure outlets.

**Solver** `simpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `constriction_ratio` | Continuous | — | 0.55 | 0.7 | 0.9 |
| `constriction_position` | Continuous | — | 0.25 | 0.45 | 0.7 |
| `branch_angle_deg` | Continuous | ° | 25 | 38 | 55 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `pressure_drop_pa` | 5.86313 Pa | — |
| Constraint | `left_flow_fraction` | 0.512709 | ≥ 0.435802 (15% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 0.0022 m background cell size at `smoke`
and 0.0011 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include idealized tubes, steady inhalation.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Idealized upper airway](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Idealized upper airway](solution_3d.png)](solution_3d.png) |

The full-domain solution uses a cutaway to expose the field inside the mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial human_upper_airways mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `y = 0 m` plane. The results show point data for `U` at
iteration 200. The longitudinal speed cut shows the throat and both branches. The left outlet
flow fraction is measured at the branch cap.

`checkMesh` reported 21,280 cells and maximum non-orthogonality of 55.46°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `mouth` | `flowRateInletVelocity` | `zeroGradient` |
| `left`, `right` | `pressureInletOutletVelocity` | `fixedValue` |
| `walls` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py human_upper_airways
```

The workflow writes to `runs/cfd_gallery/human_upper_airways/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
