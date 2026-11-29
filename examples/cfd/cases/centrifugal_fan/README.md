# Backswept centrifugal fan

[CFD case index](../../README.md#radial-and-mixed-flow-turbomachinery) · [Verification results](../../verification.md#radial-and-mixed-flow-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

A full radial fan wheel discharges into a rectangular spiral casing. Blade count, exit angle and
outlet width change efficiency at constrained pressure rise.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `outlet_angle_deg` | Continuous | ° | 30 | 48 | 62 |
| `blade_count` | Discrete integer | count | 8 | 10 | 12 |
| `outlet_width_m` | Continuous | m | 0.06 | 0.08 | 0.1 |

The optimizer proposes real values within the bounds. The case builder rounds
`blade_count` to the nearest integer before using it.

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `efficiency` | 0.718079 | — |
| Constraint | `pressure_rise_pa` | 310.194 Pa | ≥ 279.174 Pa (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include two-dimensional blades, rectangular spiral casing with a radial
slot over half a turn.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Backswept centrifugal fan](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Backswept centrifugal fan](solution_3d.png)](solution_3d.png) |

The full-domain solution uses a cutaway to expose the field inside the mesh.

Speed colors use saved fluid-cell values, including the cells next to walls.
See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric mesh of the rotor blades and hub](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The surface mesh isolates the rotor blades and hub within the fluid domain.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial centrifugal_fan mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `z = 0.095 m` plane. The results show cell data for `U` at
iteration 200. The transverse slice shows the blade passages and the path through the casing at
the selected height.

`checkMesh` reported 125,280 cells and maximum non-orthogonality of 69.51°. It reported zero
failed quality checks. The measured flow imbalance was 0.02%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_rotor`, `casing`, `hub`, `hub_rotor`, `shroud` | `noSlip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py centrifugal_fan
```

The workflow writes to `runs/cfd_gallery/centrifugal_fan/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
