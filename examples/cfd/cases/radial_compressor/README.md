# Centrifugal compressor with casing

[CFD case index](../../README.md#radial-and-mixed-flow-turbomachinery) · [Verification results](../../verification.md#radial-and-mixed-flow-turbomachinery) · [Case source](__init__.py) · [View settings](view.json)

A full radial compressor wheel discharges through a spiral casing. Backsweep and outlet width
affect efficiency and the stage pressure ratio.

**Solver** `rhoSimpleFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Design and reference measurements

### Design variables

| Variable | Type | Unit | Lower | Reference | Upper |
| --- | --- | --- | ---: | ---: | ---: |
| `backsweep_deg` | Continuous | ° | 20 | 35 | 50 |
| `outlet_width_m` | Continuous | m | 0.006 | 0.008 | 0.011 |

### Objective and constraints

| Role | Metric | Reference | Smoke campaign bound |
| --- | --- | ---: | ---: |
| **Maximize** | `efficiency` | 0.5273 | — |
| Constraint | `pressure_ratio` | 1.1173 | ≥ 1.10613 (1% margin) |

A design is feasible if the run succeeds and all listed limits are met. A failed
run or a violated limit is infeasible. Each campaign recalculates the limits
from its own reference solve at the selected level.

### Mesh fidelity

`standard` doubles the base cell counts in each refined grid direction.
The solver is configured for 200 steady iterations at `smoke`
and 2,000 at `standard`.
See the [mesh level settings](../../README.md#mesh-fidelity) for the shared options.

Model limits include two-dimensional blades, rectangular spiral casing with a radial
slot over half a turn.

## Mesh and results

| Full 3D mesh | Saved OpenFOAM field |
| --- | --- |
| [![Isometric full-domain mesh for Centrifugal compressor with casing](mesh_3d.png)](mesh_3d.png) | [![Static pressure (Pa) across the full domain for Centrifugal compressor with casing](solution_3d.png)](solution_3d.png) |

The full-domain solution uses a cutaway to expose the field inside the mesh.

See how to [read the rotating-machinery views](../../README.md#rotating-machinery-views).

### Rotor surface mesh

[![Isometric mesh of the rotor blades and hub](rotor_mesh_3d.png)](rotor_mesh_3d.png)

The surface mesh isolates the rotor blades and hub within the fluid domain.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial radial_compressor mesh section](mesh.png) | ![Static pressure (Pa) at iteration 200](results.png) |

Initial mesh and solved field on the `z = 0.031 m` plane. The results show point data for `p` at
iteration 200. The transverse static-pressure cut shows the wheel and casing at the selected
height.

`checkMesh` reported 137,808 cells and maximum non-orthogonality of 73.99°. It reported zero
failed quality checks. The measured flow imbalance was 0.22%.

## Boundary conditions

| Patches | Velocity condition | `p` condition |
| --- | --- | --- |
| `blade_rotor`, `casing`, `hub`, `hub_rotor`, `shroud` | `noSlip` | `zeroGradient` |
| `inlet` | `flowRateInletVelocity` | `zeroGradient` |
| `outlet` | `pressureInletOutletVelocity` | `fixedValue` |

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py radial_compressor
```

The workflow writes to `runs/cfd_gallery/radial_compressor/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the saved time,
field association, color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
