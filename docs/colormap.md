# ParaView Fast colormap

**Fast** became ParaView's default colormap in 6.0. It maps low values to blue and
high values to red, with more contrast across the range to reveal smaller
differences. [Kitware's announcement](https://www.kitware.com/new-default-colormap-and-background-in-next-paraview-release/) · [ParaView 6.0 release notes](https://www.kitware.com/paraview-6-0-0-release-notes/)

The examples explicitly apply Fast with Lab interpolation when rendering a
solution field. Isometric views use a white background. Publication colorbars
reuse the scene's palette and range. [Renderer](../examples/postprocessing/render.py) · [Publication script](../examples/postprocessing/publication.py)

- **OpenFOAM** uses Fast for solved-field previews, including the pump pressure
  and reconstructed axial fan flow speed. [CFD gallery](../examples/cfd/README.md) · [Centrifugal pump](../examples/cfd/cases/centrifugal_pump/README.md#mesh-and-results) · [Axial fan](../examples/cfd/cases/axial_fan/README.md#mesh-and-results)
- **FEM** uses Fast for rendered fields such as the pin-fin heat sink's
  temperature rise. [Heat sink example](../examples/postprocessing/README.md#heat-sink-fem)
