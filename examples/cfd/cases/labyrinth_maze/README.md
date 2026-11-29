# Labyrinth seal filling with water

[CFD case index](../../README.md#internal-and-process-flows) · [Verification results](../../verification.md#internal-and-process-flows) · [Case source](__init__.py) · [View settings](view.json)

Water enters an initially air-filled annular labyrinth with square teeth. Tooth count, clearance
and length are design variables in a leakage problem.

**Solver** `interFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `tooth_count` | Discrete integer | count | 3 | 5 | 7 |
| `clearance_m` | Continuous | m | 0.0004 | 0.0007 | 0.0012 |
| `length_m` | Continuous | m | 0.04 | 0.05 | 0.07 |

The optimizer proposes real values within the bounds. The case builder rounds
`tooth_count` to the nearest integer before using it.

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `leakage_m3_s` | 0.00255331 m³/s | — |
| Constraint | `length_m` | 0.05 m | ≤ 0.055 m (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base sampling counts in the two refined directions.
The wedge stays one cell thick.
The solver is configured for 50 time steps at `smoke`
and 2,000 at `standard`. The saved smoke field captures early flow evolution.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include axisymmetric, short transient from an air-filled gap.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Labyrinth seal filling with water](mesh_3d.png)](mesh_3d.png) | [![Water volume fraction across the full domain for Labyrinth seal filling with water](solution_3d.png)](solution_3d.png) |
| Solved axisymmetric wedge | [![Isometric mesh of the solved axisymmetric wedge for Labyrinth seal filling with water](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Water volume fraction in the solved axisymmetric wedge for Labyrinth seal filling with water](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 72 revolved copies of the solved wedge. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial labyrinth_maze mesh section](mesh.png) | ![Water volume fraction at t = 0.0001 s](results.png) |

Initial mesh and solved field on the `z = 0 m` plane. The results show cell data for
`alpha.water` at t = 0.0001 s. The final water volume fraction shows the start of filling in the
short smoke run. Leakage during this run describes startup.

`checkMesh` reported 3,600 cells and maximum non-orthogonality of 70.78°. It reported zero
failed quality checks. The measured transient flow mismatch was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p_rgh` condition |
| --- | --- | --- |
| `inlet` | `pressureInletOutletVelocity` | `totalPressure` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `shaft`, `walls` | `noSlip` | `fixedFluxPressure` |
| `wedge_back`, `wedge_front` | `wedge` | `wedge` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py labyrinth_maze
```

The workflow writes to `runs/cfd_gallery/labyrinth_maze/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
