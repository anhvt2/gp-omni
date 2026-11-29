# Solver run time on the motorbike geometry

[CFD case index](../../README.md#external-aerodynamics) · [Verification results](../../verification.md#external-aerodynamics) · [Case source](__init__.py) · [View settings](view.json)

The OpenFOAM tutorial motorbike geometry runs in a generated wind tunnel. Background size and
surface level change computational cost while drag is constrained.

**Solver** `simpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `surface_level` | Discrete integer | count | 3 | 4 | 5 |
| `background_cell_m` | Continuous | m | 0.3 | 0.4 | 0.6 |

The optimizer proposes real values within the bounds. The case builder rounds
`surface_level` to the nearest integer before using it.

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `execution_time_s` | 31.98 s | — |
| Constraint | `drag_coefficient` | 0.657642 | ≤ 0.822053 (25% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

Compare solver execution time at the same level, core count, and hardware.

### Mesh fidelity

The nominal background cell size is `background_cell_m` at `smoke` and half
that at `standard` (0.4 m and 0.2 m for the reference design). The rounded
`surface_level` sets the surface refinement depth at either level.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include speed benchmark. processes are set with --cores.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Solver run time on the motorbike geometry](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Solver run time on the motorbike geometry](solution_3d.png)](solution_3d.png) |

The mesh view shows the body walls. The solution shows two sections of the near-body flow.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial motorbike_benchmark mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `y = 0.03 m` plane. The results show point data for `U` at
iteration 200. The slice shows the refinement and modeled wake. The runtime metric is the solver
execution time from this machine and run configuration.

`checkMesh` reported 54,488 cells and maximum non-orthogonality of 69.41°. It also reported one
failed quality check. See the retained `log.checkMesh`. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet` | `fixedValue` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `left`, `right`, `top` | `slip` | `zeroGradient` |
| `ground`, `motorbike` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py motorbike_benchmark
```

The workflow writes to `runs/cfd_gallery/motorbike_benchmark/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
