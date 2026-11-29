# Reverse-flow cyclone

[CFD case index](../../README.md#internal-and-process-flows) · [Verification results](../../verification.md#internal-and-process-flows) · [Case source](__init__.py) · [View settings](view.json)

A tangential inlet feeds a barrel and cone with a vortex finder. The gas solution drives one-way
tracking for a single particle size.

**Solver** `simpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `cone_tip_radius_m` | Continuous | m | 0.03 | 0.038 | 0.05 |
| `finder_radius_m` | Continuous | m | 0.035 | 0.045 | 0.055 |
| `inlet_width_m` | Continuous | m | 0.03 | 0.04 | 0.05 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `capture_fraction` | 0.13 | — |
| Constraint | `pressure_drop_pa` | 270.131 Pa | ≤ 324.157 Pa (20% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 0.012 m background cell size at `smoke`
and 0.006 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
Particle tracking follows the steady flow solve at either level.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include one-way coupled particles of one size.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Reverse-flow cyclone](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Reverse-flow cyclone](solution_3d.png)](solution_3d.png) |

The full-domain solution uses a cutaway to expose the field inside the mesh.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial cyclone_separator mesh surface](mesh.png) | ![Speed \|U\| (m/s) at iteration 201](results.png) |

Oblique view of the initial mesh alongside a solved section in the `y = 0 m` plane. The results
show point data for `U` at iteration 201. The slice shows the carrier-flow speed. Particle
capture is reported separately and depends strongly on the smoke flow state.

`checkMesh` reported 27,813 cells and maximum non-orthogonality of 47.48°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `walls`, `dust` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py cyclone_separator
```

The workflow writes to `runs/cfd_gallery/cyclone_separator/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
