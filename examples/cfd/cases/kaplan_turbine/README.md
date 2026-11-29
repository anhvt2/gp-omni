# Kaplan runner behind guide vanes

[CFD case index](../../README.md#axial-turbomachinery) · [Verification results](../../verification.md#axial-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

A simplified Kaplan stage uses axial guide vanes and a runner. Guide angle, runner offset and
rotational speed affect extracted power while the design seeks efficiency.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `guide_angle_deg` | Continuous | ° | 40 | 52 | 62 |
| `runner_offset_deg` | Continuous | ° | -6 | 4 | 14 |
| `speed_ratio` | Continuous | — | 0.75 | 1 | 1.2 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `efficiency` | 0.734638 | — |
| Constraint | `output_power_w` | 4405.76 W | ≥ 3965.18 W (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include equal blade counts, frozen rotor, no tip clearance, axial guide
vanes, no spiral or draft tube.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Kaplan runner behind guide vanes](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Kaplan runner behind guide vanes](solution_3d.png)](solution_3d.png) |
| Solved periodic passage | [![Isometric mesh of the solved periodic passage for Kaplan runner behind guide vanes](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved periodic passage for Kaplan runner behind guide vanes](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 11 rotated copies of the solved passage. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

Speed colors use saved fluid-cell values, including the cells next to walls.
See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric mesh of the runner blades and hub](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The surface mesh isolates the runner blades and hub within the fluid domain.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial kaplan_turbine mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `x = 0.14 m` plane. The results show cell data for `U` at
iteration 200. The speed field is sampled along the guide-vane and runner passage. The model
omits the casing and draft tube.

`checkMesh` reported 17,496 cells and maximum non-orthogonality of 60.21°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

### Full-annulus field

![Full-annulus solved field for kaplan_turbine](annulus.png)

The transverse section at `z = 0.2275 m` shows 11 rotational copies of the solved
passage. Open `figures/solution_3d/scene.pvsm` in ParaView to inspect the joined volume
or move the cutaway to another location.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_rotor`, `blade_vane`, `hub`, `hub_rotor`, `shroud` | `noSlip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `periodic_a`, `periodic_b` | `cyclic` | `cyclic` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py kaplan_turbine
```

The workflow writes to `runs/cfd_gallery/kaplan_turbine/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
