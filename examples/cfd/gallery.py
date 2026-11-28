"""Prepare and visualize one OpenFOAM reference case from the CFD index."""

import fcntl
import gzip
import json
import os
import re
import shutil
import subprocess
import sys
from argparse import ArgumentParser
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

from periodic import annulus_copies, boundary_patches

CFD = Path(__file__).resolve().parent
REPOSITORY = CFD.parents[1]
FOAM = CFD / "container/foam.sh"
POST = CFD.parent / "postprocessing"
FIELD_LABELS = {
    ("U", "0 1 -1 0 0 0 0"): "Speed |U| (m/s)",
    ("p", "0 2 -2 0 0 0 0"): "Kinematic pressure (m²/s²)",
    ("p", "1 -1 -2 0 0 0 0"): "Static pressure (Pa)",
    ("T", "0 0 0 1 0 0 0"): "Temperature (K)",
    ("alpha.water", "0 0 0 0 0 0 0"): "Water volume fraction",
    ("egr", "0 0 0 0 0 0 0"): "EGR passive scalar",
    ("rho", "1 -3 0 0 0 0 0"): "Density (kg/m³)",
}
TIME = re.compile(r"\d+(?:\.\d*)?(?:[eE][+-]?\d+)?")


def read_json(path):
    return json.loads(path.read_text())


def container_path(path, runs):
    return (Path("/runs") / path.relative_to(runs)).as_posix()


def run(command, log=None):
    if log is None:
        subprocess.run(command, cwd=REPOSITORY, check=True)
        return
    with log.open("w") as output:
        try:
            subprocess.run(
                command, cwd=REPOSITORY, stdout=output, stderr=subprocess.STDOUT, check=True
            )
        except subprocess.CalledProcessError as error:
            raise RuntimeError(f"{command[0]} failed; see {log}") from error


def openfoam_case(case_id, base, runs, stage):
    path = base / stage
    mesh = stage == "mesh"
    if not path.exists():
        command = [
            FOAM,
            "python",
            CFD.relative_to(REPOSITORY) / "run.py",
            "mesh" if mesh else "run",
            case_id,
            "--level",
            "smoke",
            "--output",
            container_path(path, runs),
        ]
        if not mesh:
            command.append("--keep-fields")
        run(command, base / f"{stage}.log")
    marker = path / "record.json"
    if not marker.is_file():
        raise ValueError(f"{path} has no run record; choose a fresh output directory")
    record = read_json(marker)
    if (
        not record.get("passed")
        or record.get("stage") != ("meshed" if mesh else "done")
        or record.get("case") != case_id
        or record.get("level") != "smoke"
    ):
        raise ValueError(f"{marker} is not a passing {stage} record for {case_id} at smoke level")
    if not (path / "constant/polyMesh").is_dir():
        raise ValueError(f"{path} has no retained mesh; choose a fresh output directory")
    return record


def saved_time(case):
    times = [
        path.name
        for path in case.iterdir()
        if path.is_dir() and TIME.fullmatch(path.name) and Decimal(path.name) > 0
    ]
    if not times:
        raise ValueError(f"{case} has no retained solved fields; choose a fresh output directory")
    return max(times, key=Decimal)


def field_label(case, time, field):
    path = case / time / field
    opener = open
    if not path.is_file():
        path = path.with_name(f"{path.name}.gz")
        opener = gzip.open
    with opener(path, "rb") as source:
        header = source.read(8192).decode("ascii", errors="replace")
    dimensions = re.search(r"\bdimensions\s*\[([^]]+)\]", header)
    key = (field, " ".join(dimensions[1].split()) if dimensions else "")
    if key not in FIELD_LABELS:
        raise ValueError(f"unexpected dimensions for {path}: {key[1]!r}")
    return FIELD_LABELS[key]


def render_view(base, runs, stage, time, record, view, pvpython, *, name=None, wall=None):
    case = base / stage
    name = name or stage
    output = base / "figures" / name
    field = view.get("field")
    recipe = {"time": time, "view": view, "record": record}
    if wall:
        recipe["wall"] = str(wall)
    if output.exists():
        metadata = read_json(output / "figure.json")
        if field and (metadata.get("field") or {}).get("colormap") != "Fast":
            raise ValueError(f"{output} uses an older field style; move it aside and retry")
        if metadata.get("run") != recipe or any(
            not (output / name).is_file() for name in ("preview.png", "scene.pvsm", "scene.png")
        ):
            raise ValueError(f"{output} is stale; move it aside and retry")
        return metadata

    label = field_label(case, time, field) if field else None
    source = export_volume(case, runs, stage, time, field)

    output.parent.mkdir(exist_ok=True)
    with TemporaryDirectory(prefix=f".{name}-", dir=output.parent) as temporary:
        draft = Path(temporary) / name
        command = [
            pvpython,
            "--force-offscreen-rendering",
            POST / "render.py",
            source,
            draft,
            "--length-unit",
            "m",
        ]
        if field:
            command += ["--field", field, "--label", label]
        for option in ("slice", "cutaway", "frame", "view", "up", "line", "range"):
            if option in view:
                command += [f"--{option}", *(str(value) for value in view[option])]
        if "association" in view:
            command += ["--association", view["association"]]
        if "annulus_copies" in view:
            command += ["--annulus-copies", str(view["annulus_copies"])]
        if "rotation_axis" in view:
            command += ["--rotation-axis", view["rotation_axis"]]
        if "surface_faces" in view:
            command += ["--surface-faces", str(view["surface_faces"])]
        for flag in ("isometric", "reflect_y", "volume_range"):
            if view.get(flag):
                command.append(f"--{flag.replace('_', '-')}")
        if wall:
            command += ["--wall", wall]
        run(command, base / f"{name}-render.log")
        run(
            [sys.executable, POST / "publication.py", draft, "--preview"],
            base / f"{name}-publication.log",
        )
        metadata_path = draft / "figure.json"
        metadata = read_json(metadata_path) | {"run": recipe}
        metadata_path.write_text(json.dumps(metadata, indent=2) + "\n")
        draft.rename(output)
    return metadata


def export_volume(case, runs, stage, time, field):
    vtk = case / "galleryVTK"
    receipt = vtk / ".export.json"
    selection = {"time": time, "field": field}
    files = list(vtk.rglob("internal.vtu"))
    if len(files) == 1 and receipt.is_file() and read_json(receipt) == selection:
        return files[0]
    command = [
        FOAM,
        "foamToVTK",
        "-case",
        container_path(case, runs),
        "-time",
        time,
        "-name",
        vtk.name,
        "-overwrite",
        "-no-boundary",
        "-no-lagrangian",
    ]
    command += ["-fields", f"({field})"] if field else ["-no-fields"]
    run(command, case.parent / f"{stage}-vtk.log")
    files = list(vtk.rglob("internal.vtu"))
    if len(files) != 1:
        raise ValueError(f"expected one exported internal mesh in {vtk}")
    receipt.write_text(json.dumps(selection) + "\n")
    return files[0]


def export_walls(base, runs, patches):
    case = base / "mesh"
    vtk = case / "galleryWalls"
    receipt = vtk / ".export.json"
    files = list(vtk.rglob("*.vtp"))
    if len(files) == 1 and receipt.is_file() and read_json(receipt) == patches:
        return files[0]
    run(
        [
            FOAM,
            "foamToVTK",
            "-case",
            container_path(case, runs),
            "-time",
            "0",
            "-name",
            vtk.name,
            "-overwrite",
            "-no-internal",
            "-no-lagrangian",
            "-no-fields",
            "-one-boundary",
            "-patches",
            f"({' '.join(patches)})",
        ],
        base / "wall-vtk.log",
    )
    files = list(vtk.rglob("*.vtp"))
    if len(files) != 1:
        raise ValueError(f"expected one exported wall mesh in {vtk}")
    receipt.write_text(json.dumps(patches) + "\n")
    return files[0]


def isometric_views(base, recipe, runs):
    poly_mesh = base / "mesh/constant/polyMesh"
    patches = boundary_patches(poly_mesh)
    types = {name: info["type"][0] for name, info in patches.items()}
    if "empty" in types.values():
        return []
    if "wedge" in types.values():
        full = {"annulus_copies": annulus_copies(poly_mesh, wedge=True), "rotation_axis": "X"}
        seams = {"wedge_back", "wedge_front"}
    elif "periodic_a" in types:
        full = {"annulus_copies": annulus_copies(poly_mesh)}
        seams = {"periodic_a", "periodic_b"}
    elif types.get("left") in ("symmetry", "symmetryPlane"):
        full = {"reflect_y": True}
        seams = {"left"}
    else:
        full = {}
    if full:
        full["surface_faces"] = full.get("annulus_copies", 2) * sum(
            int(info["nFaces"][0]) for name, info in patches.items() if name not in seams
        )

    config = recipe.get("isometric", {})
    wall = None
    if config.get("show_body"):
        names = sorted(name for name, kind in types.items() if kind == "wall" and name != "ground")
        if not names:
            raise ValueError(f"{poly_mesh}: no body wall patches")
        wall = export_walls(base, runs, names)

    mesh = {"isometric": True}
    if wall:
        mesh["view"] = [-1, -1, 1]
    mesh.update({key: config[key] for key in ("view", "up") if key in config})
    reference = recipe["reference"]
    field = mesh | {
        key: reference[key] for key in ("field", "association", "range") if key in reference
    }
    section = config.get("section", reference["slice"])
    if wall:
        field["slice"] = section
    else:
        field["cutaway"] = recipe.get("annulus", {}).get("slice", section)
    if full and "range" not in field:
        field["volume_range"] = True

    views = [
        ("mesh_3d", "mesh", mesh | full, wall),
        ("solution_3d", "reference", field | full, wall),
    ]
    if full:
        if wall:
            mesh = mesh | {"view": [-1, 1, 1]}
            field = field | {"view": mesh["view"]}
        # The original passage or wedge is thin. Keep its full solid extent visible.
        field.pop("cutaway", None)
        views += [
            ("computational_mesh_3d", "mesh", mesh, wall),
            ("computational_solution_3d", "reference", field, wall),
        ]
    # Parts that the surrounding domain hides get a surface view of their own.
    for part in ("rotor", "body"):
        if names := config.get(f"{part}_patches"):
            if any(types.get(name) != "wall" for name in names):
                raise ValueError(f"{poly_mesh}: expected {part} walls {names}")
            surface = export_walls(base, runs, names)
            views.append((f"{part}_mesh_3d", "mesh", mesh | full, surface))
    return views


def publish_isometric(base, case_id, views):
    directory = CFD / "cases" / case_id
    with TemporaryDirectory(prefix=".isometric-", dir=directory) as temporary:
        for name, *_ in views:
            draft = Path(temporary) / f"{name}.png"
            shutil.copyfile(base / "figures" / name / "preview.png", draft)
        for draft in Path(temporary).iterdir():
            draft.replace(directory / draft.name)


def plot_probes(case, output, label):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    files = list((case / "postProcessing/pressure_probes").glob("*/p"))
    if not files:
        raise ValueError(f"{case} has no pressure probe history")
    samples = np.concatenate([np.loadtxt(path, ndmin=2) for path in sorted(files)])
    if samples.shape[1] < 2:
        raise ValueError(f"{case} pressure probe output has no probe columns")
    samples = samples[np.argsort(samples[:, 0], kind="stable")]
    seconds, first = np.unique(samples[:, 0], return_index=True)
    fig, (history, window) = plt.subplots(2, figsize=(7.08, 5.2), sharex=True, layout="constrained")
    start = len(seconds) // 3  # the fluctuation objective ignores the first third
    for index, values in enumerate(samples[first, 1:].T, 1):
        valid = np.isfinite(values) & (np.abs(values) < 1e100)
        if valid.any():
            values = np.where(valid, values, np.nan)
            history.plot(seconds, values, label=f"Probe {index}")
            late = values[start:]
            window.plot(seconds[start:], late - np.nanmean(late), label=f"Probe {index}")
    if not history.lines:
        raise ValueError(f"{case} pressure probe history has no valid samples")
    history.set(title="Full history", ylabel=label)
    window.set(
        title="Final two thirds, mean removed",
        xlabel="Simulation time (s)",
        ylabel=f"Δ {label[0].lower()}{label[1:]}",
    )
    for axis in (history, window):
        axis.grid(alpha=0.3)
    history.legend()
    with TemporaryDirectory(prefix=".probes-", dir=output.parent) as temporary:
        draft = Path(temporary) / output.name
        fig.savefig(draft, dpi=155)
        draft.replace(output)
    plt.close(fig)


def prepare_gallery(case_id, base, runs, recipe, pvpython, *, isometric_only=False, publish=False):
    mesh = openfoam_case(case_id, base, runs, "mesh")
    reference = openfoam_case(case_id, base, runs, "reference")
    if mesh["design"] != reference["design"] or mesh["mesh"] != reference["mesh"]:
        raise ValueError("mesh and reference records use different designs or mesh checks")
    time = saved_time(base / "reference")
    views = isometric_views(base, recipe, runs)
    for name, stage, view, wall in views:
        if stage == "mesh":
            render_view(base, runs, stage, "0", mesh, view, pvpython, name=name, wall=wall)
        else:
            render_view(base, runs, stage, time, reference, view, pvpython, name=name, wall=wall)
    if publish and views:
        publish_isometric(base, case_id, views)
    if isometric_only:
        return time

    render_view(base, runs, "mesh", "0", mesh, recipe["mesh"], pvpython)
    render_view(base, runs, "reference", time, reference, recipe["reference"], pvpython)
    if "annulus" in recipe:
        copies = annulus_copies(base / "reference/constant/polyMesh")
        annulus = {
            key: value
            for key, value in recipe["reference"].items()
            if key in ("field", "association")
        }
        annulus |= recipe["annulus"] | {"annulus_copies": copies}
        render_view(base, runs, "reference", time, reference, annulus, pvpython, name="annulus")
    if recipe.get("pressure_probes"):
        probe_plot = base / "figures/pressure_probes.png"
        if not probe_plot.is_file():
            label = field_label(base / "reference", time, "p")
            plot_probes(base / "reference", probe_plot, label)
    return time


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("case", help="registered CFD case ID")
    parser.add_argument("--output", type=Path, help="case directory under CFD_RUNS (default: runs)")
    parser.add_argument("--pvpython", default="pvpython", help="ParaView Python executable")
    parser.add_argument("--isometric-only", action="store_true", help="skip the original sections")
    parser.add_argument(
        "--publish", action="store_true", help="copy isometric PNGs to the case README directory"
    )
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9_]+", args.case):
        parser.error("invalid case ID")
    config = CFD / "cases" / args.case / "view.json"
    if not config.is_file():
        parser.error(f"no visualization recipe for {args.case}")
    recipe = read_json(config)
    runs = Path(os.environ.get("CFD_RUNS", REPOSITORY / "runs")).resolve()
    os.environ["CFD_RUNS"] = str(runs)
    base = (args.output or runs / "cfd_gallery" / args.case).resolve()
    if base == runs or not base.is_relative_to(runs):
        parser.error(f"--output must be inside {runs}")

    try:
        base.mkdir(parents=True, exist_ok=True)
        with (base / ".gallery.lock").open("a") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as error:
                raise RuntimeError(f"another gallery run is using {base}") from error
            time = prepare_gallery(
                args.case,
                base,
                runs,
                recipe,
                args.pvpython,
                isometric_only=args.isometric_only,
                publish=args.publish,
            )
    except (OSError, RuntimeError, ValueError) as error:
        parser.exit(1, f"{args.case}: {error}\n")

    print(f"{args.case} · {time} · {base / 'figures'}")


if __name__ == "__main__":
    main()
