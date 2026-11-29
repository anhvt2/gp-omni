# Water pipe with a 180 degree bend

[CFD case index](../../README.md#internal-and-process-flows) · [Verification results](../../verification.md#internal-and-process-flows) · [Case source](__init__.py) · [View settings](view.json)

Water flows through a constant-diameter 180° bend at a prescribed volume flow of 0.01 m³/s. The
design varies the diameter and bend radius to reduce total pressure loss under a fluid-volume
limit.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `diameter_m` | Continuous | m | 0.08 | 0.1 | 0.12 |
| `bend_radius_m` | Continuous | m | 0.15 | 0.25 | 0.4 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `pressure_loss_pa` | 627.181 Pa | — |
| Constraint | `volume_m3` | 0.0155933 m³ | ≤ 0.0171526 m³ (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include flow only, no structural analysis.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Water pipe with a 180 degree bend](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Water pipe with a 180 degree bend](solution_3d.png)](solution_3d.png) |

The full-domain solution uses a cutaway to expose the field inside the mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial pipe mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `y = 0 m` plane. The results show point data for `U` at
iteration 200. The bend-plane slice shows the curved passage. The radial profile samples speed
at the middle of the bend.

`checkMesh` reported 15,680 cells and maximum non-orthogonality of 26.06°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

![Speed |U| (m/s) sampled along a line](profile.png)

The profile runs from `(0.19, 0, 0.25)` to `(0.31, 0, 0.25)` m.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `walls` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py pipe
```

The workflow writes to `runs/cfd_gallery/pipe/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
