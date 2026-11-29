# Fighter airframe lift and drag

[CFD case index](../../README.md#external-aerodynamics) · [Verification results](../../verification.md#external-aerodynamics) · [Case source](__init__.py) · [View settings](view.json)

A generated half-span airframe contains fuselage, elliptical wing, tailplane and fin. Angle of
attack and wing twist change lift-to-drag ratio under a lift constraint.

**Solver** `simpleFoam` · **Mesh** `snappyHexMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `angle_of_attack_deg` | Continuous | ° | 1 | 4 | 10 |
| `wing_twist_deg` | Continuous | ° | -4 | -2 | 0 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `lift_to_drag` | 5.70904 | — |
| Constraint | `lift_coefficient` | 0.420168 | ≥ 0.336135 (20% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`snappyHexMesh` uses a nominal 1.0 m background cell size at `smoke`
and 0.5 m at `standard`. Surface and region refinement levels are
held fixed for the same design.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include simplified airframe, no propeller.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Fighter airframe lift and drag](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Fighter airframe lift and drag](solution_3d.png)](solution_3d.png) |
| Solved symmetry half | [![Isometric mesh of the solved symmetry half for Fighter airframe lift and drag](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved symmetry half for Fighter airframe lift and drag](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain reflects the solved half across `y = 0` and joins the two halves along that plane.
The mesh view shows the body walls. The solution shows two sections of the near-body flow.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial spitfire mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `y = 1.6 m` plane. The results show point data for `U` at
iteration 200. An off-center section crosses the wing and its near wake. The smoke mesh has a
recorded quality warning.

`checkMesh` reported 64,558 cells and maximum non-orthogonality of 67.66°. It also reported one
failed quality check. See the retained `log.checkMesh`. The measured flow imbalance was 0.00%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `inlet` | `fixedValue` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `left` | `symmetry` | `symmetry` |
| `right`, `ground`, `top` | `slip` | `zeroGradient` |
| `fuselage`, `wing`, `tailplane`, `fin` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py spitfire
```

The workflow writes to `runs/cfd_gallery/spitfire/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
