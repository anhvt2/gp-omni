# Five-blade propeller advance sweep

[CFD case index](../../README.md#axial-turbomachinery) · [Verification results](../../verification.md#axial-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

This example uses a generated propeller blade shape with axial inflow. Blade pitch and inflow
speed vary against a thrust constraint.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Level** `smoke`

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Five-blade propeller advance sweep](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Five-blade propeller advance sweep](solution_3d.png)](solution_3d.png) |
| Solved periodic passage | [![Isometric mesh of the solved periodic passage for Five-blade propeller advance sweep](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved periodic passage for Five-blade propeller advance sweep](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 5 rotated copies of the solved passage. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

Speed colors use saved fluid-cell values, including the cells next to walls.
See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric view of the reconstructed blade and hub wall mesh](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The rotor close-up shows the blade and hub patches exported from the OpenFOAM mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial potsdam_propeller mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `x = 0.12 m` plane. The results show cell data for `U` at
iteration 200. The downstream region in the longitudinal speed slice is the modeled near wake
within one periodic passage.

`checkMesh` reported 22,320 cells and maximum non-orthogonality of 64.29°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

### Full-annulus field

![Full-annulus solved field for potsdam_propeller](annulus.png)

The transverse section at `z = 0.135 m` shows 5 rotational copies of the solved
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

## Design and reference measurements

| Variable | Unit | Lower | Reference | Upper |
| --- | --- | ---: | ---: | ---: |
| `pitch_deg` | ° | 2 | 5 | 10 |
| `inflow_m_s` | m/s | 4 | 4.7 | 6 |

| Role | Metric | Reference | Campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `efficiency` | 0.738391 | — |
| Constraint | `thrust_n` | 230.022 N | ≥ 207.02 N (10% margin) |

This smoke run checks the workflow on a coarse mesh. The saved iteration is a coarse-run
reference. Model limits include axial inflow, slip far field, low tip speed ratio set by the
mesher's angle limit, own blade shape, no cavitation.

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py potsdam_propeller
```

The workflow writes to `runs/cfd_gallery/potsdam_propeller/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
