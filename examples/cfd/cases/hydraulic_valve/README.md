# Axisymmetric poppet valve

[CFD case index](../../README.md#internal-and-process-flows) · [Verification results](../../verification.md#internal-and-process-flows) · [Case source](__init__.py) · [View settings](view.json)

An axisymmetric wedge contains an idealized poppet, seat and outlet passage. Cone angle, lift
and seat radius change the flow restriction and force on the poppet.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `cone_half_angle_deg` | Continuous | ° | 30 | 42 | 55 |
| `lift_m` | Continuous | m | 0.0012 | 0.002 | 0.003 |
| `seat_radius_m` | Continuous | m | 0.0055 | 0.0064 | 0.0072 |

Geometry generation rejects a design if the minimum radial seat clearance is 0.2 mm or less.

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `pressure_loss_pa` | 9888.37 Pa | — |
| Constraint | `flow_force_n` | 0.350234 N | ≤ 0.402769 N (15% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base sampling counts in the two refined directions.
The wedge stays one cell thick.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include axisymmetric, no structural analysis.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Axisymmetric poppet valve](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Axisymmetric poppet valve](solution_3d.png)](solution_3d.png) |
| Solved axisymmetric wedge | [![Isometric mesh of the solved axisymmetric wedge for Axisymmetric poppet valve](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved axisymmetric wedge for Axisymmetric poppet valve](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 72 revolved copies of the solved wedge. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial hydraulic_valve mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `z = 0 m` plane. The results show point data for `U` at
iteration 200. The axial speed section resolves the gap at the seat. The constraint uses the
integrated force scaled from the wedge to a full turn.

`checkMesh` reported 5,010 cells and maximum non-orthogonality of 66.37°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `axis` | `slip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `plug`, `walls` | `noSlip` | `zeroGradient` |
| `wedge_back`, `wedge_front` | `wedge` | `wedge` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py hydraulic_valve
```

The workflow writes to `runs/cfd_gallery/hydraulic_valve/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
