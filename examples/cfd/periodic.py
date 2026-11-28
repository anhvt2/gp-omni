"""Read reduced-domain mesh patches and their rotational pitch."""

import gzip
import math
import re
from pathlib import Path

import numpy as np

_PATCH = re.compile(r"(?m)^\s*([\w.-]+)\s*\{([^}]+)\}")


def mesh_text(mesh: Path, name: str) -> str:
    path = mesh / name
    if path.is_file():
        return path.read_text()
    with gzip.open(path.with_suffix(".gz"), "rt") as stream:
        return stream.read()


def boundary_patches(mesh: Path) -> dict:
    return {
        name: {key: value.split() for key, value in re.findall(r"(\w+)\s+([^;]+);", body)}
        for name, body in _PATCH.findall(mesh_text(mesh, "boundary"))
        if "nFaces" in body
    }


def annulus_copies(mesh: Path, *, wedge=False) -> int:
    """Count the sectors needed to close the annulus using both cyclic face lists."""
    patches = boundary_patches(mesh)
    names = ("wedge_back", "wedge_front") if wedge else ("periodic_a", "periodic_b")
    expected = {
        "type": ["cyclic"],
        "transform": ["rotational"],
        "rotationAxis": ["(0", "0", "1)"],
        "rotationCentre": ["(0", "0", "0)"],
    }
    for name, other in zip(names, reversed(names), strict=True):
        patch = patches.get(name, {})
        if wedge:
            if patch.get("type") != ["wedge"]:
                raise ValueError(f"{mesh}: expected matching wedge patches about +x")
            continue
        if any(patch.get(key) != value for key, value in expected.items()) or patch.get(
            "neighbourPatch"
        ) != [other]:
            raise ValueError(f"{mesh}: expected matching cyclic patches about +z")

    def entries(name):
        lines = mesh_text(mesh, name).splitlines()
        return lines[lines.index("(") + 1 : -1]

    faces = entries("faces")
    first_vertices = []
    for name in names:
        patch = patches[name]
        start = int(patch["startFace"][0])
        count = int(patch["nFaces"][0])
        vertices = [
            face.split("(", 1)[1].split(")")[0].split() for face in faces[start : start + count]
        ]
        first_vertices.append(
            sorted({int(p) for face in vertices for p in face})
            if wedge
            else [int(face[0]) for face in vertices]
        )
    if not first_vertices[0] or len(first_vertices[0]) != len(first_vertices[1]):
        raise ValueError(f"{mesh}: cyclic face counts do not match")

    points = np.fromstring(" ".join(entries("points")).replace("(", "").replace(")", ""), sep=" ")
    a, b = points.reshape(-1, 3)[np.asarray(first_vertices)]
    if wedge:
        a, b = np.roll(a, -1, axis=1), np.roll(b, -1, axis=1)
        # Wedge faces can start at different vertices and have opposite winding.
        a, b = (
            side[np.lexsort((np.linalg.norm(side[:, :2], axis=1), side[:, 2]))] for side in (a, b)
        )
    sample = np.argmax(np.linalg.norm(a[:, :2], axis=1))
    x, y, _ = a[sample]
    u, v, _ = b[sample]
    pitch = math.atan2(x * v - y * u, x * u + y * v)
    copies = round(math.tau / abs(pitch)) if pitch else 0
    if copies < 2 or not math.isclose(copies * abs(pitch), math.tau, abs_tol=1e-7):
        raise ValueError(f"{mesh}: cyclic pitch does not close a full annulus")
    cos, sin = math.cos(pitch), math.sin(pitch)
    rotation = np.array(((cos, -sin, 0), (sin, cos, 0), (0, 0, 1)))
    if not np.allclose(a @ rotation.T, b, rtol=0, atol=1e-8 * np.max(np.abs(points))):
        raise ValueError(f"{mesh}: cyclic faces do not match after rotation")
    return copies
