# Three-blade propeller sizing

[CFD case index](../../README.md#axial-turbomachinery) · [Verification results](../../verification.md#axial-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

A periodic small-propeller passage varies pitch, chord fraction and diameter at fixed axial
inflow. The objective is shaft power with a thrust constraint.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `pitch_deg` | Continuous | ° | 2 | 5 | 10 |
| `chord_fraction` | Continuous | — | 0.08 | 0.12 | 0.16 |
| `diameter_m` | Continuous | m | 0.2 | 0.24 | 0.28 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `shaft_power_w` | 162.219 W | — |
| Constraint | `thrust_n` | 4.93906 N | ≥ 4.44516 N (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include axial inflow, slip far field, low tip speed ratio set by the
mesher's angle limit, fixed axial inflow in place of static hover.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Three-blade propeller sizing](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Three-blade propeller sizing](solution_3d.png)](solution_3d.png) |
| Solved periodic passage | [![Isometric mesh of the solved periodic passage for Three-blade propeller sizing](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved periodic passage for Three-blade propeller sizing](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 3 rotated copies of the solved passage. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

Speed colors use saved fluid-cell values, including the cells next to walls.
See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric view of the reconstructed blade and hub wall mesh](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The rotor close-up shows the blade and hub patches exported from the OpenFOAM mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial propeller_optimization mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `x = 0.09 m` plane. The results show cell data for `U` at
iteration 200. The speed cut represents the wake under the imposed inflow. The verification
report describes the operating assumption in place of static hover.

`checkMesh` reported 22,680 cells and maximum non-orthogonality of 66.07°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

### Full-annulus field

![Full-annulus solved field for propeller_optimization](annulus.png)

The transverse section at `z = 0.12672 m` shows 3 rotational copies of the solved
passage. Open `figures/solution_3d/scene.pvsm` in ParaView to inspect the joined volume
or move the cutaway to another location.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_rotor`, `hub`, `hub_rotor` | `noSlip` | `zeroGradient` |
| `farfield` | `slip` | `zeroGradient` |
| `inlet` | `fixedValue` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `periodic_a`, `periodic_b` | `cyclic` | `cyclic` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py propeller_optimization
```

The workflow writes to `runs/cfd_gallery/propeller_optimization/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
