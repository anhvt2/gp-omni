# Ducted axial fan, one blade passage

[CFD case index](../../README.md#axial-turbomachinery) · [Verification results](../../verification.md#axial-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

One periodic passage represents a shrouded axial fan. Inlet angle offset, blade camber, and
chord fraction change the rotor duty while a pressure-rise constraint preserves its operating
point.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `inlet_offset_deg` | Continuous | ° | -3 | 2 | 6 |
| `camber_deg` | Continuous | ° | 4 | 10 | 18 |
| `chord_fraction` | Continuous | — | 0.18 | 0.25 | 0.32 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `efficiency` | 0.925743 | — |
| Constraint | `pressure_rise_pa` | 235.652 Pa | ≥ 212.087 Pa (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include shrouded blades without tip clearance.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Ducted axial fan, one blade passage](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Ducted axial fan, one blade passage](solution_3d.png)](solution_3d.png) |
| Solved periodic passage | [![Isometric mesh of the solved periodic passage for Ducted axial fan, one blade passage](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved periodic passage for Ducted axial fan, one blade passage](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 9 rotated copies of the solved passage. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

Speed colors use saved fluid-cell values, including the cells next to walls.
See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric mesh of the rotor blades and hub](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The surface mesh isolates the rotor blades and hub within the fluid domain.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial axial_fan mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `x = 0.16 m` plane. The results show cell data for `U` at
iteration 200. The longitudinal cut crosses the periodic passage. The color field is the stored
OpenFOAM speed magnitude. The optimization variant shares this reference and varies blade count
instead of chord.

`checkMesh` reported 12,528 cells and maximum non-orthogonality of 68.98°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

### Full-annulus field

![Full-annulus solved field for axial_fan](annulus.png)

The transverse section at `z = 0.14 m` shows 9 rotational copies of the solved
passage. Open `figures/solution_3d/scene.pvsm` in ParaView to inspect the joined volume
or move the cutaway to another location.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_rotor`, `hub`, `hub_rotor`, `shroud` | `noSlip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `periodic_a`, `periodic_b` | `cyclic` | `cyclic` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py axial_fan
```

The workflow writes to `runs/cfd_gallery/axial_fan/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
