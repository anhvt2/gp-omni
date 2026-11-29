# Ball on a cantilever rod

[CFD case index](../../README.md#external-aerodynamics) · [Verification results](../../verification.md#external-aerodynamics) · [Case source](__init__.py) · [View settings](view.json)

A stationary ball and cantilever rod sit in a wind tunnel. Ball radius and rod length change
drag and estimated deflection.

**Solver** `simpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `ball_radius_m` | Continuous | m | 0.015 | 0.025 | 0.035 |
| `beam_length_m` | Continuous | m | 0.12 | 0.2 | 0.3 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `drag_n` | 1.80363 N | — |
| Constraint | `deflection_m` | 0.000222031 m | ≤ 0.000266437 m (20% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 0.032 m background cell size at `smoke`
and 0.016 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include one-way estimate from beam theory, no fluid-structure coupling.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Ball on a cantilever rod](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Ball on a cantilever rod](solution_3d.png)](solution_3d.png) |

The mesh view shows the body walls. The solution shows two sections of the near-body flow.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial beam_ball mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `y = 0.001 m` plane. The results show point data for `U` at
iteration 200. The longitudinal speed cut shows the wake behind the supported ball. Deflection
comes from a one-way beam calculation using fluid loads.

`checkMesh` reported 35,066 cells and maximum non-orthogonality of 43.77°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet` | `fixedValue` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `left`, `right`, `top` | `slip` | `zeroGradient` |
| `ground`, `ball`, `rod` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py beam_ball
```

The workflow writes to `runs/cfd_gallery/beam_ball/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
