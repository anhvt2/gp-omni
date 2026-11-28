"""Render a VTU mesh or scalar/vector field with pvpython and sample optional line data."""

import csv
import json
from argparse import ArgumentParser
from itertools import product
from pathlib import Path

import numpy as np
from paraview import servermanager, simple
from vtkmodules.util.numpy_support import vtk_to_numpy
from vtkmodules.vtkCommonCore import vtkVersion
from vtkmodules.vtkCommonDataModel import vtkUnstructuredGrid
from vtkmodules.vtkCommonExecutionModel import vtkAlgorithm
from vtkmodules.vtkFiltersCore import vtkProbeFilter
from vtkmodules.vtkFiltersGeometry import vtkDataSetSurfaceFilter
from vtkmodules.vtkFiltersSources import vtkLineSource
from vtkmodules.vtkRenderingCore import vtkColorTransferFunction

# ParaView's Fast preset uses Lab interpolation between nonuniform RGB stops.
# https://github.com/Kitware/ParaView/blob/v6.2.1/Remoting/Views/ColorMaps.json
FAST_STOPS = (
    (0.0, 0.0564, 0.0564, 0.47),
    (0.17159223942480895, 0.243, 0.46035, 0.81),
    (0.2984914818394138, 0.3568143826543521, 0.7450246485363142, 0.954367702893722),
    (0.4321287371255907, 0.6882, 0.93, 0.91791),
    (0.5, 0.8994959551205902, 0.944646394975174, 0.7686567142818399),
    (0.5882260353170073, 0.957107977357604, 0.8338185108985666, 0.5089156299842102),
    (0.7061412605695164, 0.9275207599610714, 0.6214389091739178, 0.31535705838676426),
    (0.8476395308725272, 0.8, 0.352, 0.16),
    (1.0, 0.59, 0.0767, 0.119475),
)
# https://github.com/Kitware/ParaView/blob/v6.2.1/Remoting/Application/Resources/utilities.xml
WARM_GRAY = (0.384313725, 0.364705882, 0.352941176)
COLOR_COUNT = 256
VIEW_SIZE = (1200, 700)


def fast_palette():
    transfer = vtkColorTransferFunction()
    transfer.SetColorSpaceToLab()
    for stop in FAST_STOPS:
        transfer.AddRGBPoint(*stop)
    return [transfer.GetColor(position) for position in np.linspace(0, 1, COLOR_COUNT)]


def unit(vector):
    vector = np.asarray(vector, dtype=float)
    length = np.linalg.norm(vector)
    if not np.isfinite(length) or length == 0:
        raise ValueError("directions must be finite and nonzero")
    return vector / length


def frame(view, bounds, direction, up, points=None):
    corners = np.array(list(product(*np.asarray(bounds).reshape(3, 2))))
    center = (corners.max(axis=0) + corners.min(axis=0)) / 2
    eye = unit(direction)
    up = unit(up if up is not None else ((0, 0, 1) if abs(eye[2]) < 0.9 else (0, 1, 0)))
    right = unit(np.cross(up, eye))
    vertical = np.cross(eye, right)
    points = corners if points is None else points
    horizontal, vertical_pos = (points - center) @ right, (points - center) @ vertical
    width, height = np.ptp(horizontal), np.ptp(vertical_pos)
    center += right * (horizontal.min() + horizontal.max()) / 2
    center += vertical * (vertical_pos.min() + vertical_pos.max()) / 2
    scale = 0.56 * max(height, width * VIEW_SIZE[1] / VIEW_SIZE[0])
    view.CameraParallelProjection = 1
    view.CameraFocalPoint = center.tolist()
    view.CameraPosition = (center + 3 * np.linalg.norm(np.ptp(corners, axis=0)) * eye).tolist()
    view.CameraViewUp = vertical.tolist()
    view.CameraParallelScale = scale
    return 2 * scale * VIEW_SIZE[0] / VIEW_SIZE[1]


def magnitude(values):
    if values.ndim == 1:
        return values
    if values.shape[1] != 3:
        raise ValueError("choose a scalar array or a three-component vector")
    return np.linalg.norm(values, axis=1)


def arrays(dataset, association):
    return dataset.GetPointData() if association == "POINTS" else dataset.GetCellData()


def field_values(dataset, association, field):
    data = arrays(dataset, association).GetArray(field)
    if data is None:
        raise ValueError(f"{field!r} is absent from {association.lower()} data")
    return magnitude(vtk_to_numpy(data))


def sample_profile(dataset, args):
    """Return the CSV rows and the summary of the field sampled along ``args.line``."""
    start, end = np.asarray(args.line).reshape(2, 3)
    length = float(np.linalg.norm(end - start))
    if not np.isfinite(length) or length <= 0:
        raise ValueError("profile line must have finite, distinct endpoints")

    # Remove arrays from the opposite association on a shallow copy. Some VTU files
    # carry the same field name on both points and cells.
    volume = vtkUnstructuredGrid()
    volume.ShallowCopy(dataset)
    other = "CELLS" if args.association == "POINTS" else "POINTS"
    arrays(volume, other).RemoveArray(args.field)
    line = vtkLineSource()
    line.SetPoint1(*start)
    line.SetPoint2(*end)
    line.SetResolution(args.samples - 1)
    line.SetOutputPointsPrecision(vtkAlgorithm.DOUBLE_PRECISION)
    probe = vtkProbeFilter()
    probe.SetSourceData(volume)
    probe.SetInputConnection(line.GetOutputPort())
    probe.Update()
    data = probe.GetOutput()
    values = field_values(data, "POINTS", args.field)
    valid = vtk_to_numpy(data.GetPointData().GetArray("vtkValidPointMask")).astype(bool)
    valid &= np.isfinite(values)
    if not valid.any():
        raise ValueError("the profile line has no valid samples inside the volume")

    points = start + np.linspace(0, 1, args.samples)[:, None] * (end - start)
    rows = [
        [distance, *point, value if inside else "", int(inside)]
        for distance, point, value, inside in zip(
            np.linspace(0, length, args.samples), points, values, valid
        )
    ]
    return rows, {
        "endpoints": [start.tolist(), end.tolist()],
        "samples": args.samples,
        "valid_samples": int(valid.sum()),
    }


def weld(blocks, tolerance):
    merged = simple.MergeBlocks(Input=blocks)
    merged.ToleranceIsAbsolute = 1
    merged.Tolerance = tolerance
    merged.UpdatePipeline()
    return merged


def angular_blocks(source, args):
    sectors = simple.AngularPeriodicFilter(Input=source)
    sectors.Axis = f"Axis {args.rotation_axis}"
    sectors.IterationMode = "Manual"
    sectors.NumberOfPeriods = args.annulus_copies
    sectors.RotationAngle = 360 / args.annulus_copies
    sectors.ComputeRotationsOnTheFly = 0
    return sectors


def reconstruct(source, args):
    info = source.GetDataInformation()
    cells, points = info.GetNumberOfCells(), info.GetNumberOfPoints()
    # OpenFOAM's VTK points are single precision. Allow for rounding when rotating
    # a point and matching it with the corresponding point on the next passage.
    extent = np.ptp(np.asarray(info.GetBounds()).reshape(3, 2), axis=1).max()
    tolerance = 4 * np.finfo(np.float32).eps * extent
    if args.annulus_copies:
        copies = args.annulus_copies
        blocks = angular_blocks(source, args)
    else:
        copies = 2
        mirror = simple.Reflect(Input=source)
        mirror.Plane = "Y"
        mirror.Center = 0
        mirror.CopyInput = 0
        mirror.FlipAllInputArrays = 1
        blocks = simple.GroupDatasets(Input=[source, mirror])
    merged = weld(blocks, tolerance) if args.isometric else simple.MergeBlocks(Input=blocks)
    if not args.isometric:
        merged.MergePoints = 0
        merged.UpdatePipeline()
    result = merged.GetDataInformation()
    if result.GetNumberOfCells() != cells * copies:
        raise ValueError("the reconstructed volume has an unexpected cell count")
    if args.isometric and result.GetNumberOfPoints() >= points * copies:
        raise ValueError("the reconstructed volume has no welded seam points")
    return merged


def wall_surface(args):
    wall = simple.XMLPolyDataReader(FileName=[str(args.wall.resolve())])
    if args.annulus_copies:
        return weld(angular_blocks(wall, args), 0)
    if args.reflect_y:
        reflected = simple.Reflect(Input=wall)
        reflected.Plane = "Y"
        reflected.Center = 0
        reflected.CopyInput = 1
        wall = reflected
    wall.UpdatePipeline()
    return wall


def isometric_frame(bounds, wall, section):
    if not wall:
        return bounds
    bounds = np.array(wall.GetDataInformation().GetBounds()).reshape(3, 2)
    if section:
        # Keep the near wake as well as the body. Streamwise flow is along x.
        width = np.ptp(bounds[0])
        bounds[0] += [-0.25 * width, 0.75 * width]
        axis = np.argmax(np.abs(section[3:]))
        bounds[axis, 0] = min(bounds[axis, 0], section[axis])
        bounds[axis, 1] = max(bounds[axis, 1], section[axis])
        pad = 0.12 * max(np.ptp(bounds[1]), np.ptp(bounds[2]))
        bounds[1:] += [-pad, pad]
    return bounds.flatten().tolist()


def slice_volume(source, section, triangulate):
    origin, normal = np.asarray(section).reshape(2, 3)
    sliced = simple.Slice(Input=source)
    sliced.SliceType.Origin = origin.tolist()
    sliced.SliceType.Normal = unit(normal).tolist()
    sliced.Triangulatetheslice = int(triangulate)
    sliced.UpdatePipeline()
    return sliced


def plane_clip(source, origin, normal):
    clipped = simple.Clip(Input=source)
    clipped.ClipType.Origin = list(origin)
    clipped.ClipType.Normal = list(normal)
    clipped.Invert = 1
    clipped.UpdatePipeline()
    return clipped


def body_sections(source, wall, section, bounds):
    wall_bounds = np.asarray(wall.GetDataInformation().GetBounds()).reshape(3, 2)
    lower, upper = wall_bounds[2]
    horizontal = [0, 0, lower + 0.33 * (upper - lower), 0, 0, 1]
    sections = []
    for plane in (section, horizontal):
        result = slice_volume(source, plane, triangulate=True)
        for axis, (low, high) in enumerate(np.asarray(bounds).reshape(3, 2)):
            if abs(plane[3 + axis]) == 1:
                continue
            normal = np.eye(3)[axis]
            result = plane_clip(result, normal * low, -normal)
            result = plane_clip(result, normal * high, normal)
        sections.append(result)
    group = simple.GroupDatasets(Input=sections)
    return weld(group, 0), horizontal


def render(args):
    simple._DisableFirstRenderCameraReset()
    source = simple.XMLUnstructuredGridReader(FileName=[str(args.input.resolve())])
    source.UpdatePipeline()
    original = source
    if args.annulus_copies or args.reflect_y:
        source = reconstruct(source, args)
    volume = servermanager.Fetch(source)
    if volume.GetNumberOfCells() == 0:
        raise ValueError(f"{args.input} contains no cells")
    if args.surface_faces is not None:
        surface = vtkDataSetSurfaceFilter()
        surface.SetInputData(volume)
        surface.Update()
        actual = surface.GetOutput().GetNumberOfCells()
        if actual != args.surface_faces:
            raise ValueError(
                f"reconstructed surface has {actual} faces, expected {args.surface_faces}"
            )

    direction = args.view or (
        (1, -1, 1) if args.isometric else args.slice[3:] if args.slice else (1, -1.5, 1.15)
    )
    wall = wall_surface(args) if args.wall else None
    visible = wall if wall and not args.field else source
    section = args.slice or args.cutaway
    camera_bounds = args.frame or isometric_frame(volume.GetBounds(), wall, section)
    cross_section = None
    if args.slice:
        if wall:
            visible, cross_section = body_sections(source, wall, args.slice, camera_bounds)
        else:
            visible = slice_volume(source, args.slice, triangulate=bool(args.field))
    if args.cutaway:
        origin, normal = np.asarray(args.cutaway).reshape(2, 3)
        normal = unit(normal)
        if normal @ direction < 0:
            normal = -normal
        visible = plane_clip(source, origin, normal)
    info = visible.GetDataInformation()
    if info.GetNumberOfCells() == 0:
        raise ValueError("the slice does not intersect the mesh")

    view = simple.CreateView("RenderView")
    layout = simple.CreateLayout(name="Field")
    simple.AssignViewToLayout(view=view, layout=layout, hint=0)
    layout.SetSize(*VIEW_SIZE)
    view.UseColorPaletteForBackground = 0
    view.BackgroundColorMode = "Single Color"
    background = WARM_GRAY if args.field and not args.isometric else (1, 1, 1)
    view.Background = background
    view.OrientationAxesVisibility = 0
    display = simple.Show(visible, view)
    display.Ambient = 1
    display.Diffuse = 0
    if wall and args.field:
        context = simple.Show(wall, view)
        context.SetScalarColoring(None, servermanager.GetAssociationFromString("POINTS"))
        context.DiffuseColor = [0.71, 0.77, 0.82]
        context.Ambient = 0.35
        context.Diffuse = 0.65
    bounds = camera_bounds if args.isometric else args.frame or info.GetBounds()
    points = None
    if args.isometric and not args.frame and not (wall and section) and not args.slice:
        geometry = servermanager.Fetch(wall) if wall else volume
        points = vtk_to_numpy(geometry.GetPoints().GetData())
    view_width = frame(view, bounds, direction, args.up, points)

    stats = None
    if args.field:
        data = volume if visible is source else servermanager.Fetch(visible)
        values = field_values(data, args.association, args.field)
        if not len(values) or not np.isfinite(values).all():
            raise ValueError("visible field values must be finite and nonempty")
        limits = [float(values.min()), float(values.max())]
        low, high = limits
        if args.volume_range:
            original_volume = volume if original is source else servermanager.Fetch(original)
            all_values = field_values(original_volume, args.association, args.field)
            low, high = float(all_values.min()), float(all_values.max())
        if args.range:
            low, high = args.range
        elif low == high:
            padding = max(abs(low), 1.0) * 0.01
            low, high = low - padding, high + padding
        if not np.isfinite([low, high]).all() or low >= high:
            raise ValueError("--range must be two finite, increasing values")

        simple.ColorBy(display, (args.association, args.field, "Magnitude"))
        lut = simple.GetColorTransferFunction(args.field)
        lut.AutomaticRescaleRangeMode = "Never"
        lut.ColorSpace = "Lab"
        lut.NanColor = [0, 1, 0]
        lut.Discretize = 1
        lut.NumberOfTableValues = COLOR_COUNT
        lut.RGBPoints = [
            value for x, *rgb in FAST_STOPS for value in (low + (high - low) * x, *rgb)
        ]
        display.SetScalarBarVisibility(view, False)
        stats = {
            "name": args.field,
            "label": args.label or args.field,
            "association": args.association,
            "data_range": limits,
            "color_range": [low, high],
            "colormap": "Fast",
            "color_space": "Lab",
            "color_stops": FAST_STOPS,
            "palette": fast_palette(),
        }
    else:
        display.SetScalarColoring(None, servermanager.GetAssociationFromString("POINTS"))
        display.Representation = "Surface With Edges"
        display.DiffuseColor = [0.84, 0.89, 0.93]
        display.AmbientColor = display.DiffuseColor
        display.EdgeColor = [0.19, 0.26, 0.31]
        if args.isometric:
            display.Ambient = 0.35
            display.Diffuse = 0.65
            display.EdgeColor = [0.36, 0.44, 0.52]

    # A beam axis is a line grid, which is invisible in print at the default one-pixel width.
    if volume.GetCell(0).GetCellDimension() == 1:
        display.RenderLinesAsTubes = 1
        display.LineWidth = 24
        if not args.field:
            display.LineWidth = 5
            nodes = simple.Show(simple.ExtractSurface(Input=source), view)
            nodes.Representation = "Points"
            nodes.PointSize = 11
            nodes.RenderPointsAsSpheres = 1
            nodes.SetScalarColoring(None, servermanager.GetAssociationFromString("POINTS"))
            nodes.DiffuseColor = [0.19, 0.26, 0.31]

    # Sample before creating the output, so a rejected line leaves no directory behind.
    rows, profile_info = sample_profile(volume, args) if args.line else (None, None)
    args.output.mkdir(parents=True, exist_ok=False)
    if rows is not None:
        with (args.output / "profile.csv").open("w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["distance", "x", "y", "z", "value", "valid"])
            writer.writerows(rows)
    simple.Render(view)
    simple.SaveScreenshot(
        str(args.output / "scene.png"),
        view,
        ImageResolution=[dimension * (2 if args.isometric else 4) for dimension in VIEW_SIZE],
    )
    simple.SaveState(str(args.output / "scene.pvsm"))
    return {
        "input": str(args.input.resolve()),
        **({"annulus_copies": args.annulus_copies} if args.annulus_copies else {}),
        **({"rotation_axis": args.rotation_axis} if args.annulus_copies else {}),
        **({"reflection_plane": "y=0"} if args.reflect_y else {}),
        **({"wall": str(args.wall.resolve())} if args.wall else {}),
        "length_unit": args.length_unit,
        "field": stats,
        "versions": {
            "paraview": str(simple.GetParaViewVersion()),
            "vtk": vtkVersion.GetVTKVersion(),
        },
        "geometry": {
            "points": volume.GetNumberOfPoints(),
            "cells": volume.GetNumberOfCells(),
            "bounds": list(volume.GetBounds()),
            **({"surface_faces": args.surface_faces} if args.surface_faces is not None else {}),
        },
        "view": {
            "width": view_width,
            "direction": list(direction),
            "up": list(view.CameraViewUp),
            "slice": args.slice,
            "cross_section": cross_section,
            "cutaway": args.cutaway,
            "frame": args.frame,
            "background": background,
        },
        "profile": profile_info,
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="VTU file")
    parser.add_argument("output", type=Path, help="new figure directory")
    parser.add_argument("--field", help="VTU array name; omit for a mesh plot")
    parser.add_argument("--association", choices=("POINTS", "CELLS"), default="POINTS")
    parser.add_argument(
        "--annulus-copies", type=int, help="tile a sector about an axis at the origin"
    )
    parser.add_argument("--rotation-axis", choices=("X", "Y", "Z"), default="Z")
    parser.add_argument("--isometric", action="store_true", help="white-background isometric view")
    parser.add_argument("--reflect-y", action="store_true", help="join a half model across y=0")
    parser.add_argument("--surface-faces", type=int, help="expected reconstructed exterior faces")
    parser.add_argument("--wall", type=Path, help="VTP file of physical walls to highlight")
    parser.add_argument(
        "--cutaway", type=float, nargs=6, metavar="N", help="cut plane origin and normal"
    )
    parser.add_argument("--label", help="field label including units")
    parser.add_argument("--length-unit", required=True, help="native coordinate unit, e.g. mm or m")
    parser.add_argument("--slice", type=float, nargs=6, metavar="N", help="origin then normal")
    parser.add_argument("--view", type=float, nargs=3, metavar="N", help="direction toward camera")
    parser.add_argument("--up", type=float, nargs=3, metavar="N", help="camera up direction")
    parser.add_argument(
        "--frame",
        type=float,
        nargs=6,
        metavar="N",
        help="camera bounds as xmin xmax ymin ymax zmin zmax in native units",
    )
    parser.add_argument("--range", type=float, nargs=2, metavar=("MIN", "MAX"))
    parser.add_argument(
        "--volume-range", action="store_true", help="color by the original volume range"
    )
    parser.add_argument("--line", type=float, nargs=6, metavar="N", help="profile start and end")
    parser.add_argument("--samples", type=int, default=401)
    args = parser.parse_args()
    if args.input.suffix.lower() != ".vtu" or not args.input.is_file():
        parser.error("input must be an existing VTU file")
    if args.annulus_copies is not None and args.annulus_copies < 2:
        parser.error("--annulus-copies must be at least two")
    if args.annulus_copies and args.reflect_y or args.slice and args.cutaway:
        parser.error("choose one reconstruction and one section type")
    if args.surface_faces is not None and not (args.annulus_copies or args.reflect_y):
        parser.error("--surface-faces requires a reconstructed domain")
    if args.wall and (not args.wall.is_file() or not args.isometric or args.cutaway):
        parser.error("--wall requires an existing VTP file and an isometric view without a cutaway")
    if (args.line or args.range or args.volume_range or args.label) and not args.field:
        parser.error("--line, --range, --volume-range and --label require --field")
    if args.frame:
        low, high = np.asarray(args.frame).reshape(3, 2).T
        if not np.isfinite(args.frame).all() or (low > high).any() or not (low < high).any():
            parser.error("--frame must specify finite, ordered bounds with positive extent")
    if args.samples < 2:
        parser.error("--samples must be at least 2")
    metadata = render(args)
    (args.output / "figure.json").write_text(json.dumps(metadata, indent=2) + "\n")


if __name__ == "__main__":
    main()
