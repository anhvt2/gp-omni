# Spinning dimpled ball

[CFD case index](../../README.md#external-aerodynamics) · [Verification results](../../verification.md#external-aerodynamics) · [Case source](__init__.py) · [View settings](view.json)

A generated dimpled sphere uses a prescribed rotating-wall velocity in a short compressible run.
Dimple depth and spin rate affect the measured drag and lift.

**Solver** `rhoPimpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `dimple_depth_m` | Continuous | m | 0.0002 | 0.0005 | 0.001 |
| `spin_rad_s` | Continuous | rad/s | 200 | 628 | 700 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `drag_coefficient` | 0.42064 | — |
| Constraint | `lift_coefficient` | 0.0141893 | ≥ 0.010642 (25% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 0.024 m background cell size at `smoke`
and 0.012 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 50 time steps at `smoke`
and 2,000 at `standard`. The saved smoke field captures early flow evolution.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include short transient, spinning surface without moving dimples,
no acoustics.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Spinning dimpled ball](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Spinning dimpled ball](solution_3d.png)](solution_3d.png) |

The mesh view shows the body walls. The solution shows two sections of the near-body flow.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial dimpled_ball mesh section](mesh.png) | ![Speed \|U\| (m/s) at t = 0.001 s](results.png) |

Initial mesh and solved field on the `y = 0.0007 m` plane. The results show point data for `U`
at t = 0.001 s. The near-body speed section shows the wake at the saved time. The wall model
imposes spin on fixed geometry.

`checkMesh` reported 67,095 cells and maximum non-orthogonality of 38.83°. It reported zero
failed quality checks. The measured transient flow mismatch was 0.03%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet` | `fixedValue` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `left`, `right`, `ground`, `top` | `slip` | `zeroGradient` |
| `ball` | `rotatingWallVelocity` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py dimpled_ball
```

The workflow writes to `runs/cfd_gallery/dimpled_ball/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
