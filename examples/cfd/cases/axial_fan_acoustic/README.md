# Sliding-mesh axial fan with pressure probes

[CFD case index](../../README.md#axial-turbomachinery) · [Verification results](../../verification.md#axial-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

A shrouded fan runs with a moving rotor and sliding interfaces. Speed ratio and blade count
change the local pressure fluctuations under a pressure-rise constraint.

**Solver** `pimpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `speed_ratio` | Continuous | — | 0.8 | 1 | 1.15 |
| `blade_count` | Discrete integer | count | 5 | 7 | 9 |

The optimizer proposes real values within the bounds. The case builder rounds
`blade_count` to the nearest integer before using it.

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `pressure_fluctuation_pa` | 5.38068 Pa | — |
| Constraint | `pressure_rise_pa` | 194.762 Pa | ≥ 136.333 Pa (30% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 50 time steps at `smoke`
and 2,000 at `standard`. The saved smoke field captures early flow evolution.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include probe pressures only, no far-field acoustics.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Sliding-mesh axial fan with pressure probes](mesh_3d.png)](mesh_3d.png) | [![Kinematic pressure (m²/s²) across the full domain for Sliding-mesh axial fan with pressure probes](solution_3d.png)](solution_3d.png) |

The solved mesh spans the full turn, with coupled interfaces between its mesh regions.
The full-domain solution uses a cutaway to expose the field inside the mesh.

See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric mesh of the rotor blades and hub](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The view isolates the rotor surfaces at the initial mesh position.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial axial_fan_acoustic mesh section](mesh.png) | ![Kinematic pressure (m²/s²) at t = 0.0115 s](results.png) |

Initial mesh and solved field on the `x = 0.16 m` plane. The results show point data for `p` at
t = 0.0115 s. Use the pressure slice to locate the passage at the final saved time. The probe
plot shows local pressure histories for the short transient. The objective uses the largest
probe standard deviation over the final two thirds of the samples.

`checkMesh` reported 87,696 cells and maximum non-orthogonality of 69.82°. It reported zero
failed quality checks. The measured transient flow mismatch was 0.00%.

![Local pressure as a function of simulation time at the case probes](pressure-probes.png)

The upper panel shows the full history, including the startup transient. The lower panel shows
each probe's departure from its mean over the final two thirds of the samples, the window used
to measure fluctuation. Probe values use the native pressure units written by OpenFOAM.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_rotor`, `hub_rotor`, `shroud_rotor` | `movingWallVelocity` | `zeroGradient` |
| `front_rotor`, `front_static`, `rear_rotor`, `rear_static` | `cyclicAMI` | `cyclicAMI` |
| `hub`, `shroud` | `noSlip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py axial_fan_acoustic
```

The workflow writes to `runs/cfd_gallery/axial_fan_acoustic/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
