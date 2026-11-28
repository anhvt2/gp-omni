"""Mesh and solve a FEM reference design, then render its gallery views."""

import fcntl
import json
import shutil
import subprocess
import sys
from argparse import ArgumentParser, Namespace
from importlib import import_module
from pathlib import Path
from tempfile import TemporaryDirectory

import meshio

from examples.fem.common.cases import CASES
from examples.postprocessing.fem import reflect_tetrahedra
from examples.preprocessing.fem import cantilever, prepare, solve

FEM = Path(__file__).resolve().parent
ROOT = FEM.parents[1]
POST = FEM.parent / "postprocessing"


def read_json(path):
    return json.loads(path.read_text())


def require_files(directory, names):
    for name in names:
        if not (directory / name).is_file():
            raise ValueError(f"{directory} is incomplete; use a fresh output directory")


def reference_files(case, base):
    solution = base / "reference"
    if case == "cantilever":
        design = {"root_height_mm": 60, "tip_ratio": 0.75}
        elements = 24
        if not solution.exists():
            with TemporaryDirectory(prefix=".reference-", dir=base) as temp:
                draft = Path(temp) / "reference"
                cantilever(Namespace(output=draft, elements=elements, **design))
                draft.rename(solution)
        require_files(solution, ("record.json", "mesh.vtu", "solution.vtu"))
        record = read_json(solution / "record.json")
        if (record["case"], record["design"], record["mesh"]["hermite_elements"]) != (
            case,
            design,
            elements,
        ):
            raise ValueError(f"{solution} does not contain the cantilever reference design")
        return solution / "mesh.vtu", solution / "solution.vtu", record

    module = import_module(case)
    design = module.PROBLEM.reference_design()
    mesh = base / "mesh"
    if not mesh.exists():
        with TemporaryDirectory(prefix=".mesh-", dir=base) as temp:
            draft = Path(temp) / "mesh"
            prepare(module, design, 1.0, draft)
            draft.rename(mesh)
    require_files(mesh, ("mesh.npz", "mesh.json", "mesh.vtu"))
    prepared = read_json(mesh / "mesh.json")
    if (prepared["case"], prepared["design"], prepared["mesh_scale"]) != (case, design, 1.0):
        raise ValueError(f"{mesh} does not contain the reference design")
    if not solution.exists():
        with TemporaryDirectory(prefix=".reference-", dir=base) as temp:
            draft = Path(temp) / "reference"
            solve(mesh / "mesh.npz", draft, CASES)
            draft.rename(solution)
    require_files(solution, ("record.json", "solution.vtu"))
    record = read_json(solution / "record.json")
    if any(record[key] != value for key, value in prepared.items()):
        raise ValueError(f"{solution} does not match the prepared reference mesh")
    return mesh / "mesh.vtu", solution / "solution.vtu", record


def reconstruct(base, mesh, solution, axes, record):
    output = base / "reconstructed"
    provenance = {"axes": axes, "reference": record}
    if not output.exists():
        with TemporaryDirectory(prefix=".reconstruction-", dir=base) as temp:
            draft = Path(temp) / "reconstructed"
            draft.mkdir()
            dimensions = tuple("xyz".index(axis) for axis in axes)
            for source in (mesh, solution):
                reflected = reflect_tetrahedra(meshio.read(source), dimensions)
                meshio.write(draft / source.name, reflected)
            (draft / "record.json").write_text(json.dumps(provenance, indent=2) + "\n")
            draft.rename(output)
    require_files(output, ("record.json", mesh.name, solution.name))
    if read_json(output / "record.json") != provenance:
        raise ValueError(f"{output} is stale; use a fresh output directory")
    return output / mesh.name, output / solution.name


def render_view(source, output, recipe, record, pvpython):
    provenance = {"reference": record, "view": recipe}
    asset_names = ("preview.png", "scene.pvsm", "scene.png", "figure.json")
    if output.exists():
        require_files(output, asset_names)
        metadata = read_json(output / "figure.json")
        if metadata.get("run") != provenance or metadata["input"] != str(source):
            raise ValueError(f"{output} is stale; move the figure directory aside and retry")
        return
    with TemporaryDirectory(prefix=f".{output.name}-", dir=output.parent) as temp:
        draft = Path(temp) / output.name
        command = [
            pvpython,
            "--force-offscreen-rendering",
            POST / "render.py",
            source,
            draft,
            "--isometric",
            "--length-unit",
            "mm",
        ]
        for key in ("field", "label", "association"):
            if key in recipe:
                command += [f"--{key}", recipe[key]]
        for key in ("view", "line", "range"):
            if key in recipe:
                command += [f"--{key}", *map(str, recipe[key])]
        log = output.parent.parent / f"{output.name}.log"
        with log.open("w") as stream:
            try:
                subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT, check=True)
                subprocess.run(
                    [sys.executable, POST / "publication.py", draft, "--preview"],
                    stdout=stream,
                    stderr=subprocess.STDOUT,
                    check=True,
                )
            except subprocess.CalledProcessError as error:
                raise RuntimeError(f"figure generation failed; see {log}") from error
        metadata = read_json(draft / "figure.json") | {"run": provenance}
        (draft / "figure.json").write_text(json.dumps(metadata, indent=2) + "\n")
        require_files(draft, asset_names)
        draft.rename(output)


def gallery(case, base, case_docs, pvpython, publish):
    mesh, solution, record = reference_files(case, base)
    recipe = read_json(case_docs / "view.json")
    axes = recipe.pop("reflect", [])
    mesh_view = {key: recipe[key] for key in ("view",) if key in recipe}
    reduced = []
    if axes:
        reduced = [
            ("computational_mesh_3d", mesh, mesh_view),
            ("computational_solution_3d", solution, recipe),
        ]
        mesh, solution = reconstruct(base, mesh, solution, axes, record)
    association = {"POINTS": "point", "CELLS": "cell"}[recipe.get("association", "POINTS")]
    if recipe["field"] not in record["fields"][association]:
        raise ValueError(f"{recipe['field']} is absent from reference {association} data")

    figures = base / "figures"
    figures.mkdir(exist_ok=True)
    views = [("mesh_3d", mesh, mesh_view), ("solution_3d", solution, recipe), *reduced]
    for name, source, view in views:
        render_view(source, figures / name, view, record, pvpython)
    if publish:
        with TemporaryDirectory(prefix=".gallery-", dir=case_docs) as temp:
            draft = Path(temp)
            for name, _, _ in views:
                shutil.copyfile(figures / name / "preview.png", draft / f"{name}.png")
            if "line" in recipe:
                shutil.copyfile(figures / "solution_3d/profile.png", draft / "profile.png")
            for file in draft.iterdir():
                file.replace(case_docs / file.name)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=(*CASES, "cantilever"))
    parser.add_argument("--output", type=Path, help="case output directory under runs/")
    parser.add_argument("--pvpython", default="pvpython", help="ParaView Python executable")
    parser.add_argument(
        "--publish", action="store_true", help="copy PNGs into the case README directory"
    )
    args = parser.parse_args()
    runs = (ROOT / "runs").resolve()
    base = (args.output or runs / "fem_gallery" / args.case).resolve()
    if base == runs or not base.is_relative_to(runs):
        parser.error(f"--output must be inside {runs}")
    sys.path.insert(0, str(FEM))
    try:
        base.mkdir(parents=True, exist_ok=True)
        with (base / ".gallery.lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            gallery(args.case, base, FEM / "cases" / args.case, args.pvpython, args.publish)
    except (OSError, RuntimeError, ValueError) as error:
        parser.exit(1, f"{args.case}: {error}\n")
    print(f"{args.case} · {base / 'figures'}")


if __name__ == "__main__":
    main()
