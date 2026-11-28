"""Export native quadratic tetrahedral fields to VTK XML."""

import meshio
import numpy as np

VTK_EDGES = ((0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3))
TETRA_FACES = ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))
REVERSE_TETRA = [1, 0, 2, 3]
REVERSE_TETRA10 = REVERSE_TETRA + [4, 6, 5, 8, 7, 9]


def vtk_tetrahedra(basis):
    local = basis.elem.doflocs
    mids = [(local[a] + local[b]) / 2 for a, b in VTK_EDGES]
    order = [0, 1, 2, 3, *(np.flatnonzero(np.all(local == mid, axis=1)).item() for mid in mids)]
    cells = basis.element_dofs[np.asarray(order)].T.copy()
    corners = basis.doflocs.T[cells[:, :4]]
    flipped = np.linalg.det(corners[:, 1:] - corners[:, :1]) < 0
    # Reverse vertices 0 and 1 and remap the six VTK edge nodes.
    cells[flipped] = cells[flipped][:, REVERSE_TETRA10]
    return cells


def write_solution(path, fields):
    from common.solid import static_result, von_mises

    point_data, cell_data = {}, {}
    for name, field in fields.items():
        if isinstance(field, static_result):
            components, bases = zip(*field.basis.split(field.displacement))
            basis = bases[0]
            point_data[f"{name}_displacement_mm"] = np.column_stack(components)
            stress = von_mises(field)
            mean = (stress.values * stress.weights).sum(axis=1) / stress.weights.sum(axis=1)
            cell_data[f"{name}_von_mises_mpa"] = [mean]
        else:
            basis = field.basis
            point_data[f"{name}_k"] = field.values

    meshio.write_points_cells(
        path,
        basis.doflocs.T,
        [("tetra10", vtk_tetrahedra(basis))],
        point_data=point_data,
        cell_data=cell_data,
    )
    return {"point": list(point_data), "cell": list(cell_data)}


def exterior_faces(cells):
    faces = np.sort(cells[:, TETRA_FACES].reshape(-1, 3), axis=1)
    faces, counts = np.unique(faces, axis=0, return_counts=True)
    if np.any(counts > 2):
        raise ValueError("tetrahedral mesh has non-manifold faces")
    return faces[counts == 1]


def reflect_tetrahedra(mesh, axes):
    """Reflect a tetrahedral mesh across zero planes, sharing all seam nodes."""
    (block,) = mesh.cells
    reverse = {"tetra": REVERSE_TETRA, "tetra10": REVERSE_TETRA10}[block.type]
    points, cells = mesh.points.copy(), block.data
    point_data = mesh.point_data.copy()
    cell_data = mesh.cell_data.copy()
    for axis in axes:
        coordinate = points[:, axis]
        on_plane = np.isclose(coordinate, 0, rtol=0, atol=1e-9)
        if not on_plane.any() or not (coordinate[~on_plane] > 0).all():
            raise ValueError("expected a symmetry-reduced mesh on the positive side of the plane")
        points[on_plane, axis] = 0
        exterior = exterior_faces(cells)
        seam = on_plane[exterior].all(axis=1).sum()
        if seam == 0:
            raise ValueError("no boundary faces on the symmetry plane")
        originals = ~on_plane
        indices = np.arange(len(points))
        indices[originals] = np.arange(len(points), len(points) + originals.sum())
        copy = points[originals]
        copy[:, axis] *= -1
        points = np.concatenate((points, copy))
        cells = np.concatenate((cells, indices[cells[:, reverse]]))
        if len(exterior_faces(cells)) != 2 * (len(exterior) - seam):
            raise ValueError("reflected mesh has an open symmetry seam")

        for name, values in point_data.items():
            copy = values[originals]
            if values.ndim == 2 and values.shape[1] == 3:
                if not np.allclose(values[on_plane, axis], 0, rtol=0, atol=1e-9):
                    raise ValueError(f"{name} has a nonzero normal component on the symmetry plane")
                copy[:, axis] *= -1
            point_data[name] = np.concatenate((values, copy))
        cell_data = {
            name: [np.concatenate((values, values))] for name, (values,) in cell_data.items()
        }
    return meshio.Mesh(points, [(block.type, cells)], point_data=point_data, cell_data=cell_data)
