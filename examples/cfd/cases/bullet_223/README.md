# Supersonic bullet

[CFD case index](../../README.md#external-aerodynamics) · [Verification results](../../verification.md#external-aerodynamics) · [Case source](__init__.py) · [View settings](view.json)

This archived example uses a structured axisymmetric mesh for a short compressible smoke run.

**Solver** `rhoCentralFoam` · **Mesh** structured `polyMesh` · **Gallery level** `smoke`

## Mesh and results

| Domain | Mesh | Saved OpenFOAM field |
| --- | --- | --- |
| Reconstructed full domain | [![Isometric full-domain mesh for Supersonic bullet](mesh_3d.png)](mesh_3d.png) | [![Density (kg/m³) across the full domain for Supersonic bullet](solution_3d.png)](solution_3d.png) |
| Solved axisymmetric wedge | [![Isometric mesh of the solved axisymmetric wedge for Supersonic bullet](computational_mesh_3d.png)](computational_mesh_3d.png) | [![Density (kg/m³) in the solved axisymmetric wedge for Supersonic bullet](computational_solution_3d.png)](computational_solution_3d.png) |

The full domain uses 72 revolved copies of the solved wedge. The gallery joins the matching faces across each seam.
The full-domain solution uses a cutaway to expose the field inside the mesh.

### Bullet surface mesh

[![Isometric view of the revolved bullet wall mesh](body_mesh_3d.png)](body_mesh_3d.png)

The far-field boundary hides the bullet in the full-domain view. This close-up shows the
`body` patch from the OpenFOAM mesh, revolved through 360°.

### Diagnostic sections

| Initial mesh with cell edges | Solved field |
| --- | --- |
| ![Initial bullet_223 mesh section](mesh.png) | ![Density (kg/m³) at t = 2e-06 s](results.png) |

Initial mesh and solved field on the `z = 0 m` plane. The results show point data for `rho` at t
= 2e-06 s. The density image shows the state saved after about two microseconds of simulation.
The short snapshot provides a pipeline check.

`checkMesh` reported 11,400 cells and maximum non-orthogonality of 33.50°. It reported zero
failed quality checks. The measured transient flow mismatch was 0.00%.

## Mesh fidelity and model limits

The archived reference uses the `smoke` mesh and a short compressible transient.
The axisymmetric model captures early flow evolution. See the linked verification
report for the reference check.

Model limits include axisymmetric short transient, no structural analysis.

## Reproduce the views

Set up [OpenFOAM and ParaView](../../README.md#set-up), then run from the repository root.

```bash
python3 examples/cfd/gallery.py bullet_223
```

The workflow writes to `runs/cfd_gallery/bullet_223/`. Open `figures/mesh_3d/scene.pvsm`
or `figures/solution_3d/scene.pvsm` in ParaView. The `computational_*_3d` directories contain the
original solved domain. Each `figure.json` records the saved time, field association,
color range, camera, and source run. See the
[shared workflow](../../README.md#run-one-case) for individual mesh, solve, and optimization commands.
