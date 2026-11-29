# Sliding-mesh siren

[CFD case index](../../README.md#internal-and-process-flows) · [Verification results](../../verification.md#internal-and-process-flows) · [Case source](__init__.py) · [View settings](view.json)

Slotted rotor and stator discs periodically interrupt throughflow across sliding interfaces.
Port count, gap and speed vary pressure amplitude under a pressure-drop constraint.

**Solver** `pimpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `port_count` | Discrete integer | count | 4 | 6 | 10 |
| `gap_m` | Continuous | m | 0.002 | 0.004 | 0.008 |
| `speed_rad_s` | Continuous | rad/s | 200 | 314 | 500 |

The optimizer proposes real values within the bounds. The case builder rounds
`port_count` to the nearest integer before using it.

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `pressure_amplitude_pa` | 56.1725 Pa | — |
| Constraint | `pressure_drop_pa` | 74.3219 Pa | ≤ 111.483 Pa (50% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 50 time steps at `smoke`
and 2,000 at `standard`. The saved smoke field captures early flow evolution.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include probe pressures only, short transient.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Sliding-mesh siren](mesh_3d.png)](mesh_3d.png) | [![Kinematic pressure (m²/s²) across the full domain for Sliding-mesh siren](solution_3d.png)](solution_3d.png) |

The solved mesh spans the full turn, with coupled interfaces between its mesh regions.
The full-domain solution uses a cutaway to expose the field inside the mesh.

### Rotor surface mesh

[![Isometric view of the slotted rotor wall mesh](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The duct hides the rotor in the full-domain view. This close-up shows the `rotor_walls` patch
from the OpenFOAM mesh: the slotted disc with the hub and casing bands of the rotating zone.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial mechanical_siren mesh section](mesh.png) | ![Kinematic pressure (m²/s²) at t = 0.0042 s](results.png) |

Initial mesh and solved field on the `z = 0.104 m` plane. The results show point data for `p` at
t = 0.0042 s. The transverse cut crosses the rotor ports. The local probe histories show
pressure fluctuations over the recorded short run.

`checkMesh` reported 43,776 cells and maximum non-orthogonality of 0.00°. It reported zero
failed quality checks. The measured transient flow mismatch was 0.27%.

![Local pressure as a function of simulation time at the case probes](pressure-probes.png)

The upper panel shows the full history, including the startup transient. The lower panel shows
each probe's departure from its mean over the final two thirds of the samples, the window used
to measure fluctuation. Probe values use the native pressure units written by OpenFOAM.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `front_rotor`, `front_static`, `rear_rotor`, `rear_static` | `cyclicAMI` | `cyclicAMI` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `rotor_walls` | `movingWallVelocity` | `zeroGradient` |
| `walls` | `noSlip` | `zeroGradient` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py mechanical_siren
```

The workflow writes to `runs/cfd_gallery/mechanical_siren/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
