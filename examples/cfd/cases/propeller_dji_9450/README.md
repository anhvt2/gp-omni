# Two-blade drone propeller

[CFD case index](../../README.md#axial-turbomachinery) · [Verification results](../../verification.md#axial-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

A generated small propeller uses independent root and tip pitch and a speed ratio. Shaft power
is minimized within a thrust constraint at the prescribed axial inflow.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `root_pitch_deg` | Continuous | ° | 3 | 7 | 12 |
| `tip_pitch_deg` | Continuous | ° | 1 | 4 | 8 |
| `speed_ratio` | Continuous | — | 0.85 | 1 | 1.1 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `shaft_power_w` | 176.244 W | — |
| Constraint | `thrust_n` | 4.88073 N | ≥ 4.39266 N (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include axial inflow, slip far field, low tip speed ratio set by the
mesher's angle limit, own blade shape, no acoustics.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Two-blade drone propeller](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Two-blade drone propeller](solution_3d.png)](solution_3d.png) |
| Solved periodic passage | [![Isometric mesh of the solved periodic passage for Two-blade drone propeller](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved periodic passage for Two-blade drone propeller](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 2 rotated copies of the solved passage. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

Speed colors use saved fluid-cell values, including the cells next to walls.
See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric view of the reconstructed blade and hub wall mesh](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The rotor close-up shows the blade and hub patches exported from the OpenFOAM mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial propeller_dji_9450 mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `x = 0.09 m` plane. The results show cell data for `U` at
iteration 200. The cut samples the rotor and its modeled wake. The metric table provides the
reference thrust and power.

`checkMesh` reported 22,680 cells and maximum non-orthogonality of 67.02°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

### Full-annulus field

![Full-annulus solved field for propeller_dji_9450](annulus.png)

The transverse section at `z = 0.1334 m` shows 2 rotational copies of the solved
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
python3 examples/cfd/gallery.py propeller_dji_9450
```

The workflow writes to `runs/cfd_gallery/propeller_dji_9450/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
