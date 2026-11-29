# Turbulent flat plate against a drag correlation

[CFD case index](../../README.md#external-aerodynamics) · [Verification results](../../verification.md#external-aerodynamics) · [Case source](__init__.py) · [View settings](view.json)

A structured two-dimensional wind-tunnel mesh grades wall-normal cells over a flat plate. The
objective compares the computed drag coefficient with a correlation.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `speed_m_s` | Continuous | m/s | 30 | 50 | 70 |
| `first_cell_m` | Continuous | m | 0.0002 | 0.001 | 0.003 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `drag_error` | 0.0246376 | — |
| Constraint | `cell_count` | 3800 count | ≤ 4180 count (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base sampling counts in the two refined directions.
The spanwise slab stays one cell thick. The reference grid grows from 3,800 to
15,200 cells, so the 10% cell-count allowance is applied to 15,200 at
`standard`.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include operating variables only, a pipeline check.

## Mesh and results

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial flat_plate mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `z = 0.05 m` plane. The results show point data for `U` at
iteration 200. The speed profile is normal to the plate at the documented streamwise station.
Closely spaced near-wall lines show the initial cell grading.

`checkMesh` reported 3,800 cells and maximum non-orthogonality of 0.00°. It reported zero failed
quality checks.

![Speed |U| (m/s) sampled along a line](profile.png)

The profile runs from `(1.2, 0, 0.05)` to `(1.2, 0.28, 0.05)` m.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `back`, `front` | `empty` | `empty` |
| `inlet` | `fixedValue` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `plate` | `noSlip` | `zeroGradient` |
| `top` | `slip` | `zeroGradient` |
| `upstream` | `symmetry` | `symmetry` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py flat_plate
```

The workflow writes to `runs/cfd_gallery/flat_plate/`. Open `figures/mesh/scene.pvsm`
or `figures/reference/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
