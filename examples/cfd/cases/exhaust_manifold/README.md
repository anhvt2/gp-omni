# Four-into-one exhaust manifold

[CFD case index](../../README.md#internal-and-process-flows) · [Verification results](../../verification.md#internal-and-process-flows) · [Case source](__init__.py) · [View settings](view.json)

Hot gas enters four runner ports and exits through a common collector. Runner and collector
radii and collector position affect pressure loss and volume.

**Solver** `rhoPimpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `runner_radius_m` | Continuous | m | 0.014 | 0.018 | 0.022 |
| `collector_radius_m` | Continuous | m | 0.022 | 0.028 | 0.034 |
| `collector_position_m` | Continuous | m | 0.06 | 0.135 | 0.21 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `pressure_loss_pa` | 524.467 Pa | — |
| Constraint | `volume_m3` | 0.00138367 m³ | ≤ 0.00152203 m³ (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 0.008 m background cell size at `smoke`
and 0.004 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 50 time steps at `smoke`
and 2,000 at `standard`. The saved smoke field captures early flow evolution.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include steady port flows, short transient.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Four-into-one exhaust manifold](mesh_3d.png)](mesh_3d.png) | [![Static pressure (Pa) across the full domain for Four-into-one exhaust manifold](solution_3d.png)](solution_3d.png) |

The full-domain solution uses a cutaway to expose the field inside the mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial exhaust_manifold mesh surface](mesh.png) | ![Static pressure (Pa) at t = 0.005 s](results.png) |

Oblique view of the initial mesh alongside a solved section in the `z = 0 m` plane. The results
show point data for `p` at t = 0.005 s. The section crosses the runner-merging plane. The
pressure field is a snapshot from the short compressible transient.

`checkMesh` reported 14,591 cells and maximum non-orthogonality of 51.88°. It reported zero
failed quality checks. The measured transient flow mismatch was 12.47%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `port_1`, `port_2`, `port_3`, `port_4` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `walls` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py exhaust_manifold
```

The workflow writes to `runs/cfd_gallery/exhaust_manifold/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
