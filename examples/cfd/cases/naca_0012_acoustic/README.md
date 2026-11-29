# Unsteady pressure near the NACA 0012 trailing edge

[CFD case index](../../README.md#external-aerodynamics) · [Verification results](../../verification.md#external-aerodynamics) · [Case source](__init__.py) · [View settings](view.json)

A time-dependent version of the two-dimensional airfoil case records local pressure at two
probes. Angle and speed influence the fluctuation objective and lift constraint.

**Solver** `pimpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `angle_deg` | Continuous | ° | 0 | 5 | 10 |
| `speed_m_s` | Continuous | m/s | 40 | 55 | 70 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Minimize** | `pressure_fluctuation_pa` | 31.0585 Pa | — |
| Constraint | `lift_coefficient` | 0.28268 | ≥ 0.169608 (40% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base sampling counts in the two refined directions.
The spanwise slab stays one cell thick.
The solver is configured for 50 time steps at `smoke`
and 2,000 at `standard`. The saved smoke field captures early flow evolution.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include two-dimensional short transient, probes only.

## Mesh and results

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial naca_0012_acoustic mesh section](mesh.png) | ![Kinematic pressure (m²/s²) at t = 0.001 s](results.png) |

Initial mesh and solved field on the `z = 0.05 m` plane. The results show point data for `p` at
t = 0.001 s. The image shows pressure near the airfoil at the saved time. Probe histories
describe local fluctuations within the simulated interval.

`checkMesh` reported 7,080 cells and maximum non-orthogonality of 76.99°. It reported zero
failed quality checks.

![Local pressure as a function of simulation time at the case probes](pressure-probes.png)

The upper panel shows the full history, including the startup transient. The lower panel shows
each probe's departure from its mean over the final two thirds of the samples, the window used
to measure fluctuation. Probe values use the native pressure units written by OpenFOAM. In this
smoke run both probes still drift steadily through that window, so the fluctuation value
reflects startup settling rather than periodic unsteadiness.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `airfoil` | `noSlip` | `zeroGradient` |
| `back`, `front` | `empty` | `empty` |
| `farfield` | `freestreamVelocity` | `freestreamPressure` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py naca_0012_acoustic
```

The workflow writes to `runs/cfd_gallery/naca_0012_acoustic/`. Open `figures/mesh/scene.pvsm`
or `figures/reference/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
