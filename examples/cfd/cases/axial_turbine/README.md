# Axial turbine stage

[CFD case index](../../README.md#axial-turbomachinery) · [Verification results](../../verification.md#axial-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

A periodic guide-vane and runner passage represents an axial turbine at a specified flow. Vane
angle, runner exit offset and speed ratio change extracted power and efficiency.

**Solver** `simpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `vane_angle_deg` | Continuous | ° | 50 | 60 | 68 |
| `exit_offset_deg` | Continuous | ° | -6 | 4 | 14 |
| `speed_ratio` | Continuous | — | 0.75 | 1 | 1.2 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `efficiency` | 0.759126 | — |
| Constraint | `output_power_w` | 870.898 W | ≥ 783.808 W (10% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the streamwise, spanwise, and pitchwise cell counts. For
the reference geometry, the solved passage grows from 17,496 cells at `smoke`
to 139,968 at `standard`.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include equal blade counts, frozen rotor, no tip clearance, no spiral
casing.

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Axial turbine stage](mesh_3d.png)](mesh_3d.png) | [![Speed \|U\| (m/s) across the full domain for Axial turbine stage](solution_3d.png)](solution_3d.png) |
| Solved periodic passage | [![Isometric mesh of the solved periodic passage for Axial turbine stage](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Speed \|U\| (m/s) in the solved periodic passage for Axial turbine stage](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain joins 26 rotated copies of the solved passage. The outer cylindrical
surface is the stationary shroud at a radius of 0.30 m. Fluid speed is low along
that no-slip wall. The frozen-rotor solve keeps the blade geometry fixed and
represents runner rotation at 120 rad/s through a moving reference frame. The blades
reach the shroud radius because the model assumes zero tip clearance.

The cutaway at `z = 0.1625 m` crosses the runner. The colored sectors show fluid
between blades. At iteration 200, the solver reported 24.5–35.5 m/s on the runner
blade faces and zero on the shroud. Reloading the saved `noSlip` field for VTK export
returned zero on the runner faces too. The plots therefore use the saved fluid-cell
velocities, including on surfaces next to the walls.

### Runner geometry

[![Isometric mesh of the 26 runner blades and rotating hub band](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The mesh view isolates the `blade_rotor` and `hub_rotor` surfaces so the blade
shape and spacing are visible.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial axial_turbine mesh section](mesh.png) | ![Speed \|U\| (m/s) at iteration 200](results.png) |

Initial mesh and solved field on the `x = 0.25 m` plane. The results show cell data for `U` at
iteration 200. The cut passes through the vane and runner region. The metric table reports the
shaft power associated with this reference.

`checkMesh` reported 17,496 cells and maximum non-orthogonality of 61.60°. It reported zero
failed quality checks. The measured flow imbalance was 0.00%.

### Full-annulus field

![Full-annulus solved field for axial_turbine](annulus.png)

The transverse section at `z = 0.1625 m` shows 26 rotational copies of the solved
passage. Open `figures/solution_3d/scene.pvsm` in ParaView to inspect the joined volume
or move the cutaway to another location.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_rotor`, `blade_vane`, `hub`, `hub_rotor`, `shroud` | `noSlip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |
| `periodic_a`, `periodic_b` | `cyclic` | `cyclic` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py axial_turbine
```

The workflow writes to `runs/cfd_gallery/axial_turbine/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
