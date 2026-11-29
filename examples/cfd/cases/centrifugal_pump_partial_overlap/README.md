# Sliding pump with an offset casing

[CFD case index](../../README.md#radial-and-mixed-flow-turbomachinery) · [Verification results](../../verification.md#radial-and-mixed-flow-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

A full-wheel impeller and spiral casing run with a transient partial-overlap interface. Casing
outlet offset and speed affect the power needed to maintain pressure rise.

**Solver** `pimpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `outlet_offset` | Continuous | — | 0.1 | 0.25 | 0.4 |
| `speed_ratio` | Continuous | — | 0.85 | 1 | 1.15 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `shaft_power_w` | 3842.38 W | — |
| Constraint | `pressure_rise_pa` | 65086.3 Pa | ≥ 45560.4 Pa (30% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 50 time steps at `smoke`
and 2,000 at `standard`. The saved smoke field captures early flow evolution.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include two-dimensional blades, rectangular spiral casing with a
radial slot over half a turn, short transient.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Sliding pump with an offset casing](mesh_3d.png)](mesh_3d.png) | [![Kinematic pressure (m²/s²) across the full domain for Sliding pump with an offset casing](solution_3d.png)](solution_3d.png) |

The solved mesh spans the full turn, with coupled interfaces between its mesh regions.
The full-domain solution uses a cutaway to expose the field inside the mesh.

See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric mesh of the rotor blades and hub](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The view isolates the rotor surfaces at the initial mesh position.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial centrifugal_pump_partial_overlap mesh section](mesh.png) | ![Kinematic pressure (m²/s²) at t = 0.015 s](results.png) |

Initial mesh and solved field on the `z = 0.036 m` plane. The results show cell data for `p` at
t = 0.015 s. Compare the reference snapshot with the initial mesh. The transient ends early in
the time evolution.

`checkMesh` reported 87,696 cells and maximum non-orthogonality of 70.95°. It reported zero
failed quality checks. The measured transient flow mismatch was 5.48%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_rotor`, `hub`, `hub_rotor`, `shroud`, `rotor_block` | `movingWallVelocity` | `zeroGradient` |
| `casing`, `volute_block` | `noSlip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `rotor_couple`, `volute_couple` | `cyclicACMI` | `cyclicACMI` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py centrifugal_pump_partial_overlap
```

The workflow writes to `runs/cfd_gallery/centrifugal_pump_partial_overlap/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
