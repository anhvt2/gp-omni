# Counter-rotating fan

[CFD case index](../../README.md#axial-turbomachinery) · [Verification results](../../verification.md#axial-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

Two counter-rotating blade rows exchange work with the flow. Separate cambers and a rear/front
speed ratio control the pressure rise and efficiency.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `front_camber_deg` | Continuous | ° | 4 | 9 | 16 |
| `rear_camber_deg` | Continuous | ° | 4 | 9 | 16 |
| `speed_ratio` | Continuous | — | 0.7 | 1 | 1.2 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `efficiency` | 0.947027 | — |
| Constraint | `pressure_rise_pa` | 228.633 Pa | ≥ 205.77 Pa (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include equal blade counts, frozen rotor, no tip clearance.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Counter-rotating fan](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Counter-rotating fan](solution_3d.png)](solution_3d.png) |
| Solved periodic passage | [![Isometric mesh of the solved periodic passage for Counter-rotating fan](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved periodic passage for Counter-rotating fan](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 9 rotated copies of the solved passage. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

Speed colors use saved fluid-cell values, including the cells next to walls.
See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric mesh of both blade rows and their hub surfaces](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The surface mesh isolates both blade rows and their hub surfaces within the fluid domain.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial double_rotor_fan mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `x = 0.16 m` plane. The results show cell data for `U` at
iteration 200. The longitudinal cut passes through both rows of the frozen-rotor model. Read the
image together with the reference pressure rise and efficiency.

`checkMesh` reported 17,712 cells and maximum non-orthogonality of 68.40°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

### Full-annulus field

![Full-annulus solved field for double_rotor_fan](annulus.png)

The transverse section at `z = 0.116 m` shows 9 rotational copies of the solved
passage. Open `figures/solution_3d/scene.pvsm` in ParaView to inspect the joined volume
or move the cutaway to another location.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_front`, `blade_rear`, `hub`, `hub_front`, `hub_rear`, `shroud` | `noSlip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `periodic_a`, `periodic_b` | `cyclic` | `cyclic` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py double_rotor_fan
```

The workflow writes to `runs/cfd_gallery/double_rotor_fan/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
