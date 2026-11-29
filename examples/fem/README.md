# Finite element design cases

Browse all 11 FEM examples. Ten solve 3D structural or thermal problems on
Gmsh meshes. The tapered cantilever uses a one-dimensional beam model with
its own campaign command. Each case page gives the variable types and bounds,
the objective, the feasibility limits, and the mesh settings. See the
[illustrated gallery](../README.md#finite-element-analysis) for previews.

Use [mesh preparation](../preprocessing/README.md#3d-fem) to solve a selected
3D design and export its fields for [ParaView](../postprocessing/README.md#heat-sink-fem).
The 3D cases share their meshing, solver, and campaign code in [common](common/).

## Run a case

Run from the repository root. [Gmsh](https://gmsh.info/) (GPL-2.0-or-later) and scikit-fem
are installed for the run and are not project dependencies. On a headless Linux machine
Gmsh also needs the system OpenGL libraries, such as `libglu1-mesa`.

```bash
alias fem="uv run --locked --with 'scikit-fem==12.0.2' --with 'gmsh==4.15.2' python"
fem examples/fem/drone_arm.py describe                  # variables, bounds, limits
fem examples/fem/drone_arm.py baseline                  # solve the reference design
fem examples/fem/drone_arm.py optimize drone-arm-run    # new output directory
```

A default 3D campaign solves the reference design and 44 candidates (12 random,
then 8 batches of 4). Use `--initial`, `--batches`, `--batch-size`, `--seed`, and
`--timeout-s` to adjust the campaign. Each design runs in its own single-threaded
process. The output directory holds one JSON file per design, the optimizer's
database in `bo/`, and `summary.json`.

A feasible design solves successfully and meets every fixed metric limit on
its case page. Equality at a limit is feasible. Designs that violate a limit
or fail to solve are infeasible. The 3D case scripts reject input outside the
inclusive variable bounds.

## Cases

Each case page shows its reference mesh, saved solution field, loads, and design limits.

| Case | Variables | Minimize | Subject to |
| --- | --- | --- | --- |
| [drone_arm](cases/drone_arm/README.md) | 5 | mass | tip deflection, side impact stress, first frequency |
| [l_bracket](cases/l_bracket/README.md) | 5 | mass | tip deflection, stress |
| [heat_sink](cases/heat_sink/README.md) | 4 | temperature rise | mass |
| [stiffened_panel](cases/stiffened_panel/README.md) | 4 | mass | first frequency, pressure deflection |
| [connecting_rod](cases/connecting_rod/README.md) | 6 | mass | stress, elongation, lateral deflection |
| [lifting_lug](cases/lifting_lug/README.md) | 4 | mass | stress, deflection |
| [pressure_nozzle](cases/pressure_nozzle/README.md) | 4 | mass | junction stress |
| [flexure_hinge](cases/flexure_hinge/README.md) | 4 | rotational stiffness | stress, axial and out-of-plane stiffness |
| [cold_plate](cases/cold_plate/README.md) | 5 | temperature rise | pressure drop, mass |
| [lattice_beam](cases/lattice_beam/README.md) | 4 | mass | tip deflection, stress, first frequency |
| [cantilever](cases/cantilever/README.md) | 2 | mass | tip deflection |

## Example results

One campaign per case with seed 0 and default settings, on Linux x86-64. "Best" is the
best feasible design among the reference and the 44 candidates.

| Case | Reference | Best | Change | Feasible candidates |
| --- | --- | --- | --- | --- |
| drone_arm | 0.05971 kg | 0.05665 kg | -5% | 13 of 44 |
| l_bracket | 0.1476 kg | 0.1016 kg | -31% | 19 of 44 |
| heat_sink | 55.91 K | 39.91 K | -29% | 14 of 44 |
| stiffened_panel | 0.3139 kg | 0.3139 kg | 0% | 17 of 44 |
| connecting_rod | 0.2962 kg | 0.2499 kg | -16% | 12 of 44 |
| lifting_lug | 0.7302 kg | 0.7302 kg | 0% | 10 of 44 |
| pressure_nozzle | 36.07 kg | 30.61 kg | -15% | 18 of 44 |
| flexure_hinge | 27.38 N m/rad | 2.817 N m/rad | -90% | 11 of 44 |
| cold_plate | 11.46 K | 10.57 K | -8% | 12 of 44 |
| lattice_beam | 0.01559 kg | 0.01559 kg | 0% | 16 of 44 |

**The optimizer underperforms on several cases.** In five of them plain space-filling
sampling with the same budget is estimated to do better, and three campaigns did not
improve on the reference. An infeasible incumbent can prevent improvement in the
constrained optimizer. These figures report the designs found within the stated budget.

## Assumptions and limits

- These are optimization demonstrations, not design qualifications. Validate any design
  for its actual duty.
- Small-deflection linear elasticity and steady conduction. No contact, fatigue, buckling
  or plasticity. Pin loads are cosine tractions.
- The heat sink uses an assumed film coefficient that depends on the pin gap. The cold
  plate uses the Dittus-Boelter and Blasius correlations with a uniform coolant
  temperature.
- `stress_mpa` is a volume-weighted percentile of the von Mises stress (99th or higher,
  sometimes away from supports), not the peak, which depends on the mesh at corners.
- Constraint limits were calibrated for the demonstration from 80 designs per case. They
  are not code allowables.
- Meshes differ slightly between platforms, so results can differ in the third digit.

## Verification

`tests/test_fem_solvers.py` compares the solvers with closed-form tension, Timoshenko
deflection, beam frequencies and conduction. `tests/test_fem_cases.py` checks every case
at its reference and bound corners, and `tests/test_fem_campaign.py` checks the campaign.
The tests use Gmsh and scikit-fem.

```bash
uv run --locked --group dev --with 'scikit-fem==12.0.2' --with 'gmsh==4.15.2' \
  pytest tests/test_fem_solvers.py tests/test_fem_cases.py tests/test_fem_campaign.py
```

## Mesh fidelity

For the 3D cases, `--mesh-scale` is a positive multiplier for the global and any local
Gmsh target lengths, with a default of 1.0. Values below 1.0 refine the mesh.
Curvature sizing and the quadratic tetrahedral element formulation are held fixed.
The documented reference comparison at scale 0.7 changed each measured metric by
less than 2% for the ten 3D reference designs.

```bash
fem examples/fem/flexure_hinge.py baseline --mesh-scale 1.0
fem examples/fem/flexure_hinge.py baseline --mesh-scale 0.7
```

Use the same scale for the reference and candidates within a campaign. The
[cantilever](cases/cantilever/README.md#mesh-fidelity) uses its own beam element count.

## Mesh and solution gallery

The case pages show the reference finite element meshes and solved stress,
displacement or temperature fields on the undeformed geometry. The 3D views use
an isometric camera, a white background and the Fast colormap for solution fields.
Mesh edges show the tetrahedral corner connectivity. Saved 3D fields use quadratic
tetrahedra.
The pressure nozzle includes the solved quarter and the full vessel segment
reconstructed by reflection. The cantilever shows its one-dimensional beam mesh
and deflection along the span.

Run from the repository root. Use an off-screen-capable ParaView installation with
`pvpython` on your path. Use `--pvpython` to select an executable or wrapper.
See the [ParaView environment notes](../postprocessing/README.md).

```bash
mkdir -p runs
uv venv --python 3.12 runs/.venv_engineering
uv pip install --python runs/.venv_engineering/bin/python \
  gmsh==4.15.2 scikit-fem==12.0.2 meshio==5.3.5 matplotlib
runs/.venv_engineering/bin/python -m examples.fem.gallery drone_arm
```

The gallery creates or reuses a reference mesh and solve under
`runs/fem_gallery/<case>/`. Open `figures/mesh_3d/scene.pvsm` or
`figures/solution_3d/scene.pvsm` in ParaView. Each `figure.json` records the
reference design, selected field, and camera. Use `--publish` to copy the PNGs
into the case page directory.

## Tapered aluminum cantilever

Minimize the mass of a 600 mm cantilever with a 45 mm fixed width and a 1 kN tip load.
The optimizer varies the root height and the ratio of tip height to root height, subject
to a 1.5 mm tip deflection limit. The scikit-fem model uses cubic Hermite beam elements,
an ideal clamp, and small elastic deflections.

```bash
uv run --locked --with 'scikit-fem==12.0.2' python examples/fem/cantilever.py runs/cantilever
```

The script reports the best feasible dimensions, mass, and tip deflection. The run
directory holds the optimization observations and feasibility flags.
The [cantilever case page](cases/cantilever/README.md) shows the reference beam mesh and deflection.
