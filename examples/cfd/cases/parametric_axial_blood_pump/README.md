# Miniature axial blood pump

[CFD case index](../../README.md#axial-turbomachinery) · [Verification results](../../verification.md#axial-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

A small rotor and stator move a single-phase blood analogue through a periodic annulus. Pitch,
hub ratio and rotor speed change the measured blade-wall shear while maintaining pressure rise.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `pitch_deg` | Continuous | ° | 0 | 4 | 8 |
| `hub_ratio` | Continuous | — | 0.4 | 0.5 | 0.62 |
| `speed_rad_s` | Continuous | rad/s | 500 | 650 | 800 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `wall_shear_pa` | 134.486 Pa | — |
| Constraint | `pressure_rise_pa` | 5053.08 Pa | ≥ 4295.12 Pa (15% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include equal blade counts, frozen rotor, no tip clearance, wall shear
in place of a blood damage model.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Miniature axial blood pump](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Miniature axial blood pump](solution_3d.png)](solution_3d.png) |
| Solved periodic passage | [![Isometric mesh of the solved periodic passage for Miniature axial blood pump](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved periodic passage for Miniature axial blood pump](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 5 rotated copies of the solved passage. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

Speed colors use saved fluid-cell values, including the cells next to walls.
See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric mesh of the rotor blades and hub](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The surface mesh isolates the rotor blades and hub within the fluid domain.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial parametric_axial_blood_pump mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `x = 0.0045 m` plane. The results show cell data for `U`
at iteration 200. The speed image shows the passage flow. The reported wall-shear quantity is a
case metric derived from the rotor wall fields.

`checkMesh` reported 16,848 cells and maximum non-orthogonality of 70.12°. It reported zero
failed quality checks. The measured flow imbalance was 0.01%.

### Full-annulus field

![Full-annulus solved field for parametric_axial_blood_pump](annulus.png)

The transverse section at `z = 0.0096 m` shows 5 rotational copies of the solved
passage. Open `figures/solution_3d/scene.pvsm` in ParaView to inspect the joined volume
or move the cutaway to another location.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_rotor`, `blade_stator`, `hub`, `hub_rotor`, `shroud` | `noSlip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `periodic_a`, `periodic_b` | `cyclic` | `cyclic` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py parametric_axial_blood_pump
```

The workflow writes to `runs/cfd_gallery/parametric_axial_blood_pump/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
