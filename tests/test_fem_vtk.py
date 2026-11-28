"""Check that the VTK export preserves quadratic interpolation and vector components."""

import sys
from pathlib import Path

import numpy as np
import pytest

meshio = pytest.importorskip("meshio")
skfem = pytest.importorskip("skfem")

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "examples/fem"), str(ROOT)]

from common import solid

from examples.postprocessing.fem import (
    VTK_EDGES,
    exterior_faces,
    reflect_tetrahedra,
    write_solution,
)


def test_quadratic_tetrahedron_export(tmp_path):
    mesh = skfem.MeshTet()
    basis = skfem.Basis(mesh, solid.ELEMENT)
    functions = (lambda x: 2 * x[0], lambda x: -x[1], lambda x: 3 * x[2])
    displacement = np.zeros(basis.N)
    for function, dofs in zip(functions, basis.split_indices()):
        displacement[dofs] = function(basis.doflocs[:, dofs])
    result = solid.static_result(basis, displacement, solid.material(1_000, 0.25, 1.0))
    path = tmp_path / "solution.vtu"
    write_solution(path, {"load": result})

    exported = meshio.read(path)
    assert exported.cells[0].type == "tetra10"
    points = exported.points[exported.cells[0].data]
    vertices = points[:, :4]
    assert np.all(np.linalg.det(vertices[:, 1:] - vertices[:, :1]) > 0)
    for node, (a, b) in enumerate(((0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3)), start=4):
        np.testing.assert_allclose(points[:, node], (vertices[:, a] + vertices[:, b]) / 2)
    np.testing.assert_allclose(
        exported.point_data["load_displacement_mm"],
        np.column_stack([function(exported.points.T) for function in functions]),
    )
    stress = solid.von_mises(result)
    np.testing.assert_allclose(exported.cell_data["load_von_mises_mpa"][0], stress.values[:, 0])


@pytest.mark.parametrize("quadratic", [False, True])
def test_quarter_reconstruction_welds_seams_and_preserves_fields(quadratic):
    corners = np.vstack((np.zeros(3), np.eye(3)))
    points = corners
    cell_type = "tetra"
    if quadratic:
        points = np.vstack((corners, [(corners[a] + corners[b]) / 2 for a, b in VTK_EDGES]))
        cell_type = "tetra10"
    mesh = meshio.Mesh(
        points,
        [(cell_type, np.arange(len(points))[None, :])],
        point_data={"displacement": 2 * points, "temperature": points.sum(axis=1)},
        cell_data={"stress": [np.array([17.0])]},
    )
    rebuilt = reflect_tetrahedra(mesh, (0, 1))
    cells = rebuilt.cells[0].data
    assert rebuilt.cells[0].type == cell_type
    assert cells.shape == (4, len(points))
    assert len(np.unique(rebuilt.points, axis=0)) == len(rebuilt.points)
    outer = rebuilt.points[exterior_faces(cells)]
    assert not (outer[:, :, :2] == 0).all(axis=1).any()
    vertices = rebuilt.points[cells[:, :4]]
    assert np.all(np.linalg.det(vertices[:, 1:] - vertices[:, :1]) > 0)
    if quadratic:
        for node, (a, b) in enumerate(VTK_EDGES, start=4):
            np.testing.assert_allclose(
                rebuilt.points[cells[:, node]], (vertices[:, a] + vertices[:, b]) / 2
            )
    np.testing.assert_allclose(rebuilt.point_data["displacement"], 2 * rebuilt.points)
    np.testing.assert_allclose(
        rebuilt.point_data["temperature"], np.abs(rebuilt.points).sum(axis=1)
    )
    np.testing.assert_allclose(rebuilt.cell_data["stress"][0], np.full(4, 17.0))
