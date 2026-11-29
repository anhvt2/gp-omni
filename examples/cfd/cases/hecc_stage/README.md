# Compressor stage with a vaned diffuser

[CFD case index](../../README.md#radial-and-mixed-flow-turbomachinery) · [Verification results](../../verification.md#radial-and-mixed-flow-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

This representative centrifugal stage couples a backswept impeller to a vaned diffuser. Speed
and diffuser angle change the efficiency and pressure ratio.

**Solver** `rhoSimpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `speed_ratio` | Continuous | — | 0.8 | 1 | 1.1 |
| `diffuser_angle_deg` | Continuous | ° | 50 | 60 | 66 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `efficiency` | 0.566428 | — |
| Constraint | `pressure_ratio` | 1.10207 | ≥ 1.09105 (1% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include representative stage with equal impeller and diffuser blade
counts.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Compressor stage with a vaned diffuser](mesh_3d.png)](mesh_3d.png) | [![Static pressure (Pa) across the full domain for Compressor stage with a vaned diffuser](solution_3d.png)](solution_3d.png) |
| Solved periodic passage | [![Isometric mesh of the solved periodic passage for Compressor stage with a vaned diffuser](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Static pressure (Pa) in the solved periodic passage for Compressor stage with a vaned diffuser](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 15 rotated copies of the solved passage. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric mesh of the rotor blades and hub](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The surface mesh isolates the rotor blades and hub within the fluid domain.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial hecc_stage mesh section](mesh.png) | ![Static pressure (Pa) at iteration 200](results.png) |

Initial mesh and solved field on the `z = 0.029 m` plane. The results show point data for `p` at
iteration 200. The pressure cut shows part of one impeller and diffuser sector at the selected
height.

`checkMesh` reported 15,984 cells and maximum non-orthogonality of 72.05°. It reported zero
failed quality checks. The measured flow imbalance was 0.20%.

### Full-annulus field

![Full-annulus solved field for hecc_stage](annulus.png)

The transverse section at `z = 0.029 m` shows 15 rotational copies of the solved
passage. Open `figures/solution_3d/scene.pvsm` in ParaView to inspect the joined volume
or move the cutaway to another location.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_diffuser`, `blade_rotor`, `hub`, `hub_rotor`, `shroud` | `noSlip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `periodic_a`, `periodic_b` | `cyclic` | `cyclic` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py hecc_stage
```

The workflow writes to `runs/cfd_gallery/hecc_stage/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
