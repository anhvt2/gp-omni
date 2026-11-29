# Engineering design examples

Explore the reference meshes and results for all 11 FEM cases and 49 OpenFOAM cases.
Optimization case pages show the design variables, their bounds and types, the
objective direction, and the limits that determine feasibility.

## Finite element analysis

[All 11 FEM cases](fem/README.md#cases) · [FEM setup and run commands](fem/README.md#run-a-case)

The FEM previews show solution fields on the undeformed reference geometry. Each
case page includes the actual solver mesh and reproduction commands.

| [Drone motor arm](fem/cases/drone_arm/README.md) | [Gusseted L bracket](fem/cases/l_bracket/README.md) | [Pin-fin heat sink](fem/cases/heat_sink/README.md) |
| --- | --- | --- |
| ![Side-impact von Mises stress (MPa)](fem/cases/drone_arm/solution_3d.png) | ![Tip-load von Mises stress (MPa)](fem/cases/l_bracket/solution_3d.png) | ![Temperature rise (K)](fem/cases/heat_sink/solution_3d.png) |

| [Stiffened panel](fem/cases/stiffened_panel/README.md) | [Connecting rod](fem/cases/connecting_rod/README.md) | [Lifting lug](fem/cases/lifting_lug/README.md) |
| --- | --- | --- |
| ![Pressure-load displacement (mm)](fem/cases/stiffened_panel/solution_3d.png) | ![Tension-load von Mises stress (MPa)](fem/cases/connecting_rod/solution_3d.png) | ![Bearing-load von Mises stress (MPa)](fem/cases/lifting_lug/solution_3d.png) |

| [Pressure vessel nozzle](fem/cases/pressure_nozzle/README.md) | [Flexure hinge](fem/cases/flexure_hinge/README.md) | [Liquid cold plate](fem/cases/cold_plate/README.md) |
| --- | --- | --- |
| ![Pressure-load von Mises stress (MPa)](fem/cases/pressure_nozzle/solution_3d.png) | ![Bending von Mises stress (MPa)](fem/cases/flexure_hinge/solution_3d.png) | ![Temperature rise (K)](fem/cases/cold_plate/solution_3d.png) |

| [Lattice beam](fem/cases/lattice_beam/README.md) | [Tapered aluminum cantilever](fem/cases/cantilever/README.md) |
| --- | --- |
| ![Tip-load displacement (mm)](fem/cases/lattice_beam/solution_3d.png) | ![Downward deflection along the 600 mm span under a 1 kN tip load](fem/cases/cantilever/profile.png) |

## Computational fluid dynamics

[All 49 CFD cases](cfd/README.md#cases) · [OpenFOAM setup](cfd/README.md#set-up) ·
[Verification and model limits](cfd/verification.md)

The CFD previews show saved fields from coarse reference runs. Each 3D case links to
isometric mesh and solution views, including the full-domain reconstruction where applicable.
Rotating machinery case pages also show the rotor surface mesh.

### Axial turbomachinery

| [Ducted axial fan](cfd/cases/axial_fan/README.md) | [Axial fan blade count](cfd/cases/axial_fan_optimization/README.md) | [Axial fan acoustics](cfd/cases/axial_fan_acoustic/README.md) |
| --- | --- | --- |
| ![Isometric view of Speed ∣U∣ (m/s) for Ducted axial fan](cfd/cases/axial_fan/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Axial fan blade count](cfd/cases/axial_fan_optimization/solution_3d.png) | ![Isometric view of Kinematic pressure (m²/s²) for Axial fan acoustics](cfd/cases/axial_fan_acoustic/solution_3d.png) |

| [Counter-rotating fan](cfd/cases/double_rotor_fan/README.md) | [Axial water pump with stator](cfd/cases/axial_pump/README.md) | [Miniature axial blood pump](cfd/cases/parametric_axial_blood_pump/README.md) |
| --- | --- | --- |
| ![Isometric view of Speed ∣U∣ (m/s) for Counter-rotating fan](cfd/cases/double_rotor_fan/solution_3d.png) | ![Isometric view of Kinematic pressure (m²/s²) for Axial water pump with stator](cfd/cases/axial_pump/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Miniature axial blood pump](cfd/cases/parametric_axial_blood_pump/solution_3d.png) |

| [Axial turbine stage](cfd/cases/axial_turbine/README.md) | [Kaplan turbine](cfd/cases/kaplan_turbine/README.md) | [Marine propeller in open water](cfd/cases/ship_hull_propeller/README.md) |
| --- | --- | --- |
| ![Isometric view of Speed ∣U∣ (m/s) for Axial turbine stage](cfd/cases/axial_turbine/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Kaplan turbine](cfd/cases/kaplan_turbine/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Marine propeller in open water](cfd/cases/ship_hull_propeller/solution_3d.png) |

| [Potsdam propeller advance sweep](cfd/cases/potsdam_propeller/README.md) | [Two-blade drone propeller](cfd/cases/propeller_dji_9450/README.md) | [Three-blade propeller sizing](cfd/cases/propeller_optimization/README.md) |
| --- | --- | --- |
| ![Isometric view of Speed ∣U∣ (m/s) for Potsdam propeller advance sweep](cfd/cases/potsdam_propeller/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Two-blade drone propeller](cfd/cases/propeller_dji_9450/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Three-blade propeller sizing](cfd/cases/propeller_optimization/solution_3d.png) |

| [Three-blade wind turbine](cfd/cases/wind_turbine/README.md) | [Subsonic axial compressor stage](cfd/cases/axial_compressor/README.md) |
| --- | --- |
| ![Isometric view of Speed ∣U∣ (m/s) for Three-blade wind turbine](cfd/cases/wind_turbine/solution_3d.png) | ![Isometric view of Static pressure (Pa) for Subsonic axial compressor stage](cfd/cases/axial_compressor/solution_3d.png) |

### Radial and mixed-flow turbomachinery

| [Volute water pump](cfd/cases/centrifugal_pump/README.md) | [Pump impeller and casing](cfd/cases/centrifugal_pump_optimization/README.md) | [Sliding pump with offset casing](cfd/cases/centrifugal_pump_partial_overlap/README.md) |
| --- | --- | --- |
| ![Isometric view of Kinematic pressure (m²/s²) for Volute water pump](cfd/cases/centrifugal_pump/solution_3d.png) | ![Isometric view of Kinematic pressure (m²/s²) for Pump impeller and casing](cfd/cases/centrifugal_pump_optimization/solution_3d.png) | ![Isometric view of Kinematic pressure (m²/s²) for Sliding pump with offset casing](cfd/cases/centrifugal_pump_partial_overlap/solution_3d.png) |

| [Small centrifugal blood pump](cfd/cases/fda_pump/README.md) | [Backswept centrifugal fan](cfd/cases/centrifugal_fan/README.md) | [Francis turbine with casing and guide vanes](cfd/cases/francis_turbine/README.md) |
| --- | --- | --- |
| ![Isometric view of Speed ∣U∣ (m/s) for Small centrifugal blood pump](cfd/cases/fda_pump/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Backswept centrifugal fan](cfd/cases/centrifugal_fan/solution_3d.png) | ![Isometric view of Kinematic pressure (m²/s²) for Francis turbine with casing and guide vanes](cfd/cases/francis_turbine/solution_3d.png) |

| [Hot-gas radial inflow turbine](cfd/cases/radial_turbine/README.md) | [Centrifugal compressor with casing](cfd/cases/radial_compressor/README.md) | [Centrifugal compressor with vaned diffuser](cfd/cases/hecc_stage/README.md) |
| --- | --- | --- |
| ![Isometric view of Static pressure (Pa) for Hot-gas radial inflow turbine](cfd/cases/radial_turbine/solution_3d.png) | ![Isometric view of Static pressure (Pa) for Centrifugal compressor with casing](cfd/cases/radial_compressor/solution_3d.png) | ![Isometric view of Static pressure (Pa) for Centrifugal compressor with vaned diffuser](cfd/cases/hecc_stage/solution_3d.png) |

The bundled volute pump also has a [standalone sizing workflow](cfd/cases/centrifugal_pump/README.md#standalone-pump-sizing).

### Internal and process flows

| [180-degree pipe bend](cfd/cases/pipe/README.md) | [Nine-diameter pipe bend](cfd/cases/parametric_pipe/README.md) | [Axisymmetric poppet valve](cfd/cases/hydraulic_valve/README.md) |
| --- | --- | --- |
| ![Isometric view of Speed ∣U∣ (m/s) for 180-degree pipe bend](cfd/cases/pipe/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Nine-diameter pipe bend](cfd/cases/parametric_pipe/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Axisymmetric poppet valve](cfd/cases/hydraulic_valve/solution_3d.png) |

| [Labyrinth seal filling with water](cfd/cases/labyrinth_maze/README.md) | [Ventilated room](cfd/cases/human_comfort/README.md) | [Rushton turbine in a stirred vessel](cfd/cases/rushton_impeller/README.md) |
| --- | --- | --- |
| ![Isometric view of Water volume fraction for Labyrinth seal filling with water](cfd/cases/labyrinth_maze/solution_3d.png) | ![Isometric view of Temperature (K) for Ventilated room](cfd/cases/human_comfort/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Rushton turbine in a stirred vessel](cfd/cases/rushton_impeller/solution_3d.png) |

| [Sliding-mesh siren](cfd/cases/mechanical_siren/README.md) | [Butterfly valve in a water line](cfd/cases/water_valve/README.md) | [Intake manifold with exhaust gas recirculation](cfd/cases/intake_manifold_egr/README.md) |
| --- | --- | --- |
| ![Isometric view of Kinematic pressure (m²/s²) for Sliding-mesh siren](cfd/cases/mechanical_siren/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Butterfly valve in a water line](cfd/cases/water_valve/solution_3d.png) | ![Isometric view of EGR passive scalar for Intake manifold with exhaust gas recirculation](cfd/cases/intake_manifold_egr/solution_3d.png) |

| [Four-into-one exhaust manifold](cfd/cases/exhaust_manifold/README.md) | [Reverse-flow cyclone](cfd/cases/cyclone_separator/README.md) |
| --- | --- |
| ![Isometric view of Static pressure (Pa) for Four-into-one exhaust manifold](cfd/cases/exhaust_manifold/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Reverse-flow cyclone](cfd/cases/cyclone_separator/solution_3d.png) |

| [Idealized upper airway](cfd/cases/human_upper_airways/README.md) | [Pelton turbine distributor](cfd/cases/pelton_distributor/README.md) |
| --- | --- |
| ![Isometric view of Speed ∣U∣ (m/s) for Idealized upper airway](cfd/cases/human_upper_airways/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Pelton turbine distributor](cfd/cases/pelton_distributor/solution_3d.png) |

### External aerodynamics

| [Turbulent flat plate](cfd/cases/flat_plate/README.md) | [NACA 0012 airfoil in two dimensions](cfd/cases/naca_0012/README.md) | [NACA 0012 trailing-edge acoustics](cfd/cases/naca_0012_acoustic/README.md) |
| --- | --- | --- |
| ![Flow speed (m/s) at iteration 200 for Turbulent flat plate](cfd/cases/flat_plate/results.png) | ![Flow speed (m/s) at iteration 200 for NACA 0012 airfoil in two dimensions](cfd/cases/naca_0012/results.png) | ![Pressure time series at the probes for NACA 0012 trailing-edge acoustics](cfd/cases/naca_0012_acoustic/pressure-probes.png) |

| [Supersonic bullet](cfd/cases/bullet_223/README.md) | [Ahmed reference car body, half model](cfd/cases/ahmed_body/README.md) | [Solver run time on the motorbike geometry](cfd/cases/motorbike_benchmark/README.md) |
| --- | --- | --- |
| ![Isometric view of Density (kg/m³) for Supersonic bullet](cfd/cases/bullet_223/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Ahmed reference car body, half model](cfd/cases/ahmed_body/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Solver run time on the motorbike geometry](cfd/cases/motorbike_benchmark/solution_3d.png) |

| [Train car nose shape and yaw](cfd/cases/train_aerodynamics/README.md) | [Fighter airframe lift and drag](cfd/cases/spitfire/README.md) | [Tall building in an atmospheric wind profile](cfd/cases/building_wind_load/README.md) |
| --- | --- | --- |
| ![Isometric view of Speed ∣U∣ (m/s) for Train car nose shape and yaw](cfd/cases/train_aerodynamics/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Fighter airframe lift and drag](cfd/cases/spitfire/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Tall building in an atmospheric wind profile](cfd/cases/building_wind_load/solution_3d.png) |

| [Spinning dimpled ball](cfd/cases/dimpled_ball/README.md) | [Ball on a cantilever rod](cfd/cases/beam_ball/README.md) |
| --- | --- |
| ![Isometric view of Speed ∣U∣ (m/s) for Spinning dimpled ball](cfd/cases/dimpled_ball/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Ball on a cantilever rod](cfd/cases/beam_ball/solution_3d.png) |

| [Simplified open-wheel racing car](cfd/cases/formula_one/README.md) | [Simplified notchback sedan](cfd/cases/drivaer/README.md) |
| --- | --- |
| ![Isometric view of Speed ∣U∣ (m/s) for Simplified open-wheel racing car](cfd/cases/formula_one/solution_3d.png) | ![Isometric view of Speed ∣U∣ (m/s) for Simplified notchback sedan](cfd/cases/drivaer/solution_3d.png) |

## Meshes and figures

[Prepare meshes and export solver fields](preprocessing/README.md) ·
[Render ParaView scenes, sample VTK profiles, and export figures](postprocessing/README.md)

Run commands from the repository root and use a fresh directory under `runs/` for each
mesh or simulation. [Numerical examples](../tests/numerical/) and
[analytical benchmarks](../tests/bo_functions/) live under `tests/`.
