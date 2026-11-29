# Pump impeller and casing shape

[CFD case index](../../README.md#radial-and-mixed-flow-turbomachinery) · [Verification results](../../verification.md#radial-and-mixed-flow-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

A generated backswept impeller turns water into a rectangular spiral casing. Blade angles and
exit width affect hydraulic efficiency under a head constraint.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `outlet_angle_deg` | Continuous | ° | 40 | 55 | 65 |
| `outlet_width_m` | Continuous | m | 0.016 | 0.022 | 0.028 |
| `inlet_offset_deg` | Continuous | ° | -4 | 2 | 6 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `efficiency` | 0.742331 | — |
| Constraint | `head_m` | 7.82996 m | ≥ 7.04696 m (10% margin) |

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
| [![Isometric full-domain mesh for Pump impeller and casing shape](mesh_3d.png)](mesh_3d.png) | [![Kinematic pressure (m²/s²) across the full domain for Pump impeller and casing shape](solution_3d.png)](solution_3d.png) |

The full-domain solution uses a cutaway to expose the field inside the mesh.

See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric mesh of the rotor blades and hub](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The surface mesh isolates the rotor blades and hub within the fluid domain.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial centrifugal_pump_optimization mesh section](mesh.png) | ![Kinematic pressure (m²/s²) at iteration 200](results.png) |

Initial mesh and solved field on the `z = 0.036 m` plane. The results show point data for `p` at
iteration 200. The transverse pressure cut passes through the outer portion of the impeller and
spiral casing.

`checkMesh` reported 87,696 cells and maximum non-orthogonality of 69.54°. It reported zero
failed quality checks. The measured flow imbalance was 0.16%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_rotor`, `casing`, `hub`, `hub_rotor`, `shroud` | `noSlip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py centrifugal_pump_optimization
```

The workflow writes to `runs/cfd_gallery/centrifugal_pump_optimization/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
