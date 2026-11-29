# OpenFOAM design cases

Browse all 49 registered cases by family. Each case page shows the model, mesh, and
saved reference field. Optimization case pages also include variable types and
bounds, the objective, and the criteria for feasibility. See the
[illustrated gallery](../README.md#computational-fluid-dynamics) for previews.

The previews use coarse `smoke` reference runs. They check the workflow and are
not mesh-converged results. The [verification report](verification.md) describes
the checks, recorded mesh warnings, and model limits. The
[CFD Support case studies](https://www.cfdsupport.com/case-studies/) inspired
these models.

## Cases

### Axial turbomachinery

| Case | Example |
| --- | --- |
| [`axial_fan`](cases/axial_fan/README.md) | Ducted axial fan, one blade passage |
| [`axial_fan_optimization`](cases/axial_fan_optimization/README.md) | Axial fan with a free blade count |
| [`axial_fan_acoustic`](cases/axial_fan_acoustic/README.md) | Sliding-mesh axial fan with pressure probes |
| [`double_rotor_fan`](cases/double_rotor_fan/README.md) | Counter-rotating fan |
| [`axial_pump`](cases/axial_pump/README.md) | Axial water pump with stator |
| [`parametric_axial_blood_pump`](cases/parametric_axial_blood_pump/README.md) | Miniature axial blood pump |
| [`axial_turbine`](cases/axial_turbine/README.md) | Axial turbine stage |
| [`kaplan_turbine`](cases/kaplan_turbine/README.md) | Kaplan runner behind guide vanes |
| [`ship_hull_propeller`](cases/ship_hull_propeller/README.md) | Marine propeller in open water |
| [`potsdam_propeller`](cases/potsdam_propeller/README.md) | Five-blade propeller advance sweep |
| [`propeller_dji_9450`](cases/propeller_dji_9450/README.md) | Two-blade drone propeller |
| [`propeller_optimization`](cases/propeller_optimization/README.md) | Three-blade propeller sizing |
| [`wind_turbine`](cases/wind_turbine/README.md) | Three-blade wind turbine |
| [`axial_compressor`](cases/axial_compressor/README.md) | Subsonic axial compressor stage |

### Radial and mixed-flow turbomachinery

| Case | Example |
| --- | --- |
| [`centrifugal_pump`](cases/centrifugal_pump/README.md) | Volute water pump on the bundled reference mesh |
| [`centrifugal_pump_optimization`](cases/centrifugal_pump_optimization/README.md) | Pump impeller and casing shape |
| [`centrifugal_pump_partial_overlap`](cases/centrifugal_pump_partial_overlap/README.md) | Sliding pump with an offset casing |
| [`fda_pump`](cases/fda_pump/README.md) | Small centrifugal blood pump |
| [`centrifugal_fan`](cases/centrifugal_fan/README.md) | Backswept centrifugal fan |
| [`francis_turbine`](cases/francis_turbine/README.md) | Francis turbine with casing and guide vanes |
| [`radial_turbine`](cases/radial_turbine/README.md) | Hot-gas radial inflow turbine |
| [`radial_compressor`](cases/radial_compressor/README.md) | Centrifugal compressor with casing |
| [`hecc_stage`](cases/hecc_stage/README.md) | Compressor stage with a vaned diffuser |

### Internal and process flows

| Case | Example |
| --- | --- |
| [`pipe`](cases/pipe/README.md) | Water pipe with a 180 degree bend |
| [`parametric_pipe`](cases/parametric_pipe/README.md) | Bend with nine free diameters |
| [`hydraulic_valve`](cases/hydraulic_valve/README.md) | Axisymmetric poppet valve |
| [`labyrinth_maze`](cases/labyrinth_maze/README.md) | Labyrinth seal filling with water |
| [`human_comfort`](cases/human_comfort/README.md) | Ventilated room with a seated occupant |
| [`rushton_impeller`](cases/rushton_impeller/README.md) | Rushton turbine in a stirred vessel |
| [`mechanical_siren`](cases/mechanical_siren/README.md) | Sliding-mesh siren |
| [`water_valve`](cases/water_valve/README.md) | Butterfly valve in a water line |
| [`intake_manifold_egr`](cases/intake_manifold_egr/README.md) | Intake manifold with exhaust gas recirculation |
| [`exhaust_manifold`](cases/exhaust_manifold/README.md) | Four-into-one exhaust manifold |
| [`cyclone_separator`](cases/cyclone_separator/README.md) | Reverse-flow cyclone |
| [`human_upper_airways`](cases/human_upper_airways/README.md) | Idealized upper airway |
| [`pelton_distributor`](cases/pelton_distributor/README.md) | Pelton turbine distributor |

### External aerodynamics

| Case | Example |
| --- | --- |
| [`flat_plate`](cases/flat_plate/README.md) | Turbulent flat plate against a drag correlation |
| [`naca_0012`](cases/naca_0012/README.md) | NACA 0012 airfoil in two dimensions |
| [`naca_0012_acoustic`](cases/naca_0012_acoustic/README.md) | Unsteady pressure near the NACA 0012 trailing edge |
| [`bullet_223`](cases/bullet_223/README.md) | Archived compressible smoke reference |
| [`ahmed_body`](cases/ahmed_body/README.md) | Ahmed reference car body, half model |
| [`motorbike_benchmark`](cases/motorbike_benchmark/README.md) | Solver run time on the motorbike geometry |
| [`train_aerodynamics`](cases/train_aerodynamics/README.md) | Train car nose shape and yaw |
| [`spitfire`](cases/spitfire/README.md) | Fighter airframe lift and drag |
| [`building_wind_load`](cases/building_wind_load/README.md) | Tall building in an atmospheric wind profile |
| [`dimpled_ball`](cases/dimpled_ball/README.md) | Spinning dimpled ball |
| [`beam_ball`](cases/beam_ball/README.md) | Ball on a cantilever rod |
| [`formula_one`](cases/formula_one/README.md) | Simplified open-wheel racing car |
| [`drivaer`](cases/drivaer/README.md) | Simplified notchback sedan |

## Set up

Build the image from the repository root. It contains OpenCFD OpenFOAM v2406 and
the locked Python environment with foamlib and Gmsh.

```bash
examples/cfd/container/foam.sh build
```

Install ParaView with `pvpython` and use host Python 3.10 or later with Matplotlib for the
preview layout. Verify that ParaView can render off-screen. Some Linux builds
require an accessible X display even in off-screen mode. The
[post-processing guide](../postprocessing/README.md) describes the environment
used for the figures.

## Run one case

Run commands from the repository root. For example, to build, solve and visualize
the [pipe bend](cases/pipe/README.md), run:

```bash
python3 examples/cfd/gallery.py pipe
```

The gallery creates or reuses a passing smoke mesh and a solved reference with retained
fields. It exports the selected field and saved time to VTK and renders white-background
isometric views alongside the original cross-sections. Internal flows use a cutaway to
show the field inside the domain. External body cases show the meshed body walls and
sections through the nearby flow. Two-dimensional cases with `empty` patches use planar views.

| Figure directories | Content |
| --- | --- |
| `mesh_3d`, `solution_3d` | Full-domain mesh and saved field |
| `computational_mesh_3d`, `computational_solution_3d` | Original periodic passage, symmetry half, or axisymmetric wedge |
| `rotor_mesh_3d` | Wall mesh of an open or enclosed rotor |
| `body_mesh_3d` | Wall mesh of a part that the surrounding domain hides |
| `mesh`, `reference`, `annulus` | Diagnostic sections, including a transverse annulus section where applicable |

For a periodic passage, the gallery reads the pitch from the paired mesh faces and
rotates the saved mesh and vectors through 360°. It similarly revolves an axisymmetric
wedge or reflects a symmetry half. The reconstruction welds shared points at those seams
and carries over the saved field. Full-domain solves use their existing meshes, including
any AMI coupling between rotating and stationary regions.

```bash
python3 examples/cfd/gallery.py axial_fan --isometric-only --publish
```

Use `--isometric-only` to skip the diagnostic sections and `--publish` to copy the
isometric PNGs into the case README directory. Each figure under
`runs/cfd_gallery/<case-id>/figures/` includes a preview, an editable `scene.pvsm`,
and `figure.json` provenance. In ParaView, show the upstream volume to inspect the full
field or adjust the cutaway. If the run directory has moved, redirect the state to the
matching export in `mesh/galleryVTK/`, `reference/galleryVTK/` or `mesh/galleryWalls/`.
Use `examples/postprocessing/publication.py` with a figure directory to render a
publication figure.

Use `--output` for a fresh gallery directory under `runs/`. Set `CFD_RUNS` to
change the host runs directory, which the launcher mounts at `/runs`. If an
export or render fails, read the named log and rerun the gallery command to
reuse the passing OpenFOAM runs. To refresh an older field preview or apply a
changed view recipe, move aside the affected directory under `figures/` and
rerun the gallery command with the retained OpenFOAM run.

The underlying commands work independently:

```bash
foam=examples/cfd/container/foam.sh
"$foam" python examples/cfd/run.py list
"$foam" python examples/cfd/run.py describe pipe
"$foam" python examples/cfd/run.py mesh pipe --output /runs/pipe_mesh
"$foam" python examples/cfd/run.py run pipe --output /runs/pipe --keep-fields
"$foam" python examples/cfd/run.py run pipe --output /runs/pipe_b \
    --design '{"diameter_m": 0.105, "bend_radius_m": 0.24}'
"$foam" python examples/cfd/run.py verify --output /runs/verify
"$foam" python examples/cfd/run.py verify --family radial_turbo --output /runs/verify_radial
```

Use a fresh output directory for each mesh or solve. `verify` resumes in its own
directory, skipping passing cases. The run requires at least 30 GB free.
Passing solves remove meshes and fields by default, retaining dictionaries,
logs, measurements, and `record.json`. Use `--keep-fields` when you plan to
export fields. A mesh-only run retains its mesh.

Use `--cores N` to set MPI processes and `--timeout-s` to set the wall time limit
per design. The default timeout is 1,800 seconds.

## Mesh fidelity

| Level | Structured grid | `snappyHexMesh` background grid | Solver budget |
| --- | --- | --- | --- |
| `smoke` (default) | Base sampling counts | Base nominal cell size | 200 steady iterations or 50 transient steps |
| `standard` | Twice the base sampling counts in refined directions | Half the nominal cell size, with the same local refinement levels for a fixed design | 2,000 steady iterations or transient steps |

Case builders can keep fixed grid directions or apply minimum counts. Where enabled,
`standard` also uses a second-order momentum discretization. The bundled
[centrifugal pump](cases/centrifugal_pump/README.md#mesh-fidelity) reuses the same
mesh at both levels and changes the iteration budget. The verification report
covers `smoke` reference runs.

Build both reference meshes to compare the grid settings for a case.

```bash
foam=examples/cfd/container/foam.sh
"$foam" python examples/cfd/run.py mesh axial_turbine --level smoke --output /runs/axial_turbine_smoke
"$foam" python examples/cfd/run.py mesh axial_turbine --level standard --output /runs/axial_turbine_standard
```

A campaign uses one level for both its reference and candidates.

## Rotating machinery views

The 3D solution shows the fluid domain. Where a case has a casing or shroud, the
outer band is the outer boundary of that domain. Its colors show the plotted
fluid quantity. The separate rotor surface mesh isolates the selected OpenFOAM
wall patches so the blades and hub are visible.

Steady moving-reference-frame cases that plot speed set `"association": "CELLS"`
in `view.json`, so the gallery uses the saved fluid-cell values. Reloading a saved
`noSlip` velocity field can assign zero speed to rotating wall faces in the VTK
export. At the casing, the plotted cell value is the speed in the adjacent fluid.
The common Fast scale still shows genuinely low values in blue. See the
[axial turbine runtime check](cases/axial_turbine/README.md#mesh-and-results).

The speed scales of the open propellers and the wind turbine start at zero, so
their free stream does not take the low end of the scale.

## Optimization

```bash
foam=examples/cfd/container/foam.sh
"$foam" python examples/cfd/run.py optimize axial_fan --output /runs/axial_fan_bo --loop batch --cores 2
```

The campaign solves the reference first and uses it to scale the objective and
set the constraint bounds at the selected level. For a reference metric `r` and
margin `m`, a lower bound is `r - m × abs(r)` and an upper bound is
`r + m × abs(r)`. Both bounds are inclusive.

A candidate is feasible when the run succeeds and every campaign bound is met.
Run checks cover mesh validity, solver completion, finite measurements, and flow
imbalance where reported. The campaign treats failed runs as infeasible.
An input outside the inclusive variable bounds is rejected before the run.

Defaults are eight random designs and four batches of two. Use `--loop async`
for asynchronous optimization. The campaign writes the best feasible design and
the active bounds to `summary.json`.

The constrained optimizer can take its best-so-far value from an infeasible
point, which can prevent improvement. Multi-objective and multi-fidelity
acquisitions are outside the supported workflow.

## Centrifugal water pump

The [dedicated pump case](cases/centrifugal_pump/README.md) includes the gallery
views and the commands for the longer standalone pump sizing workflow.

## Source layout

The [case directories](cases/) hold individual case definitions and view
recipes. The family modules share geometry and model helpers. The [foam
directory](foam/) holds the shared meshing, solver, measurement and optimization
pipeline. There are three mesh paths:

- Structured meshes are written as OpenFOAM `polyMesh` directly.
- `snappyHexMesh` uses generated surfaces, with Gmsh used for the internal CAD cases.
  You can substitute your own closed surface in the corresponding geometry routine.
- The bundled centrifugal pump reads its distributed mesh and case inputs.

Matching `cyclic` boundaries are used for rotationally periodic faces. Earlier
non-conforming `cyclicAMI` coupling could introduce artificial swirl in twisted
rotating passages and inflate the measured efficiency.

Code in this directory follows the repository license. The [bundled
pump](pump_case/README.md) retains GPL-3.0 licensing, and the motorbike surface is
read from the OpenFOAM installation at run time.
