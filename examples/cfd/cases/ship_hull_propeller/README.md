# Marine propeller in open water

[CFD case index](../../README.md#axial-turbomachinery) · [Verification results](../../verification.md#axial-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

An open-water periodic propeller case uses prescribed axial inflow. Pitch, chord and speed alter
efficiency while thrust is constrained.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `pitch_deg` | Continuous | ° | 2 | 5 | 10 |
| `chord_fraction` | Continuous | — | 0.1 | 0.14 | 0.18 |
| `speed_ratio` | Continuous | — | 0.85 | 1 | 1.1 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `efficiency` | 0.737813 | — |
| Constraint | `thrust_n` | 59.7048 N | ≥ 53.7343 N (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include axial inflow, slip far field, low tip speed ratio set by the
mesher's angle limit, no hull.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Marine propeller in open water](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Marine propeller in open water](solution_3d.png)](solution_3d.png) |
| Solved periodic passage | [![Isometric mesh of the solved periodic passage for Marine propeller in open water](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved periodic passage for Marine propeller in open water](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 4 rotated copies of the solved passage. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

Speed colors use saved fluid-cell values, including the cells next to walls.
See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric view of the reconstructed blade and hub wall mesh](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The rotor close-up shows the blade and hub patches exported from the OpenFOAM mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial ship_hull_propeller mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `x = 0.12 m` plane. The results show cell data for `U` at
iteration 200. The meridional slice samples flow through and behind the representative blade
passage. The domain contains the propeller and a slip far field.

`checkMesh` reported 22,320 cells and maximum non-orthogonality of 64.62°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

### Full-annulus field

![Full-annulus solved field for ship_hull_propeller](annulus.png)

The transverse section at `z = 0.135 m` shows 4 rotational copies of the solved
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
python3 examples/cfd/gallery.py ship_hull_propeller
```

The workflow writes to `runs/cfd_gallery/ship_hull_propeller/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
