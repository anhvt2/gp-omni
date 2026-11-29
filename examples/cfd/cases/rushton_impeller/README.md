# Rushton turbine in a stirred vessel

[CFD case index](../../README.md#internal-and-process-flows) · [Verification results](../../verification.md#internal-and-process-flows) · [Case source](__init__.py) · [View settings](view.json)

A six-blade disc turbine drives circulation in an unbaffled vessel. Diameter, clearance and
speed change shaft power while preserving the measured mixing speed.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `impeller_diameter_m` | Continuous | m | 0.22 | 0.267 | 0.32 |
| `impeller_height_m` | Continuous | m | 0.2 | 0.27 | 0.4 |
| `speed_rad_s` | Continuous | rad/s | 7 | 10.5 | 16 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `shaft_power_w` | 18.2863 W | — |
| Constraint | `mean_speed_m_s` | 0.198483 m/s | ≥ 0.178634 m/s (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include single phase, flat bottom.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Rushton turbine in a stirred vessel](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Rushton turbine in a stirred vessel](solution_3d.png)](solution_3d.png) |

The full-domain solution uses a cutaway to expose the field inside the mesh.

Speed colors use saved fluid-cell values, including the cells next to walls.
See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Impeller surface mesh

[![Isometric view of the impeller and shaft wall mesh](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The vessel hides the impeller in the full-domain view. This close-up shows the `impeller` and
`shaft` patches from the OpenFOAM mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial rushton_impeller mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `y = 0 m` plane. The results show cell data for `U` at
iteration 200. The vertical cut shows the circulation speed in the single-phase vessel. The
shaft-power objective is derived from torque.

`checkMesh` reported 65,466 cells and maximum non-orthogonality of 0.00°. It reported zero
failed quality checks.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `bottom`, `impeller`, `tank` | `noSlip` | `zeroGradient` |
| `lid` | `slip` | `zeroGradient` |
| `shaft` | `rotatingWallVelocity` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py rushton_impeller
```

The workflow writes to `runs/cfd_gallery/rushton_impeller/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
