# Tall building in an atmospheric wind profile

[CFD case index](../../README.md#external-aerodynamics) · [Verification results](../../verification.md#external-aerodynamics) · [Case source](__init__.py) · [View settings](view.json)

A tapered, twisted tower with chamfered corners sits in an atmospheric inlet velocity profile.
The design varies its taper, twist and chamfer under a volume constraint.

**Solver** `simpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `taper_ratio` | Continuous | — | 0.6 | 0.85 | 1 |
| `twist_deg` | Continuous | ° | 0 | 30 | 90 |
| `chamfer_fraction` | Continuous | — | 0.02 | 0.08 | 0.2 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `base_moment_coefficient` | 0.427046 | — |
| Constraint | `volume_m3` | 0.0569177 m³ | ≥ 0.0540718 m³ (5% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 0.18 m background cell size at `smoke`
and 0.09 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include generic tower, steady wind.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Tall building in an atmospheric wind profile](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Tall building in an atmospheric wind profile](solution_3d.png)](solution_3d.png) |

The mesh view shows the body walls. The solution shows two sections of the near-body flow.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial building_wind_load mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `y = 0.01 m` plane. The results show point data for `U` at
iteration 200. The longitudinal cut shows the wind profile and tower wake. The base-moment
coefficient comes from integrated tower loads.

`checkMesh` reported 62,300 cells and maximum non-orthogonality of 47.02°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet` | `atmBoundaryLayerInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `left`, `right`, `top` | `slip` | `zeroGradient` |
| `ground`, `tower` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py building_wind_load
```

The workflow writes to `runs/cfd_gallery/building_wind_load/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
