[✏️ Edit this page](https://github.com/shashikushwaha/nxopenkit-docs/blob/main/index.md)

# NXOpenKit

```{image} _static/nxopenkit-logo.svg
:alt: NXOpenKit logo
:width: 520px
:align: left
```

<br clear="left">

**A modern Python toolkit for Siemens NX Open development.**

NXOpenKit simplifies Siemens NX automation by providing a clean, type-safe, and developer-friendly API on top of NX Open. It reduces boilerplate code, improves readability, and enhances productivity when developing NX automation solutions.

---

## Features

- 🚀 Simplified NX Open workflows
- 📝 Full type hints and IDE autocomplete support
- ⚡ Faster automation development
- 🏗 Modular architecture
- 📦 Easy package installation
- 🔍 Improved code readability and maintainability

---

## Key Benefits

- Write less code
- Improve script readability
- Better IDE support with type hints
- Easier onboarding for new developers
- Consistent API patterns across NX objects

---

## Why NXOpenKit?

Developing directly with NX Open often involves repetitive code and navigating complex object hierarchies. NXOpenKit provides a more intuitive interface while preserving the flexibility of the native NX Open API.

### Example

#### Native NX Open

```python
import math
import NXOpen
    
theSession  = NXOpen.Session.GetSession()
results = theSession.Parts.OpenActiveDisplay(filePath, NXOpen.DisplayPartOption.AllowAdditional)
workPart = theSession.Parts.Work
bodiesCol = Session.work_part().Bodies
for body in bodiesCol:
    print(body.Name)

```

#### NXOpenKit

```python
from nxopenkit import Part

part1 = Part.open_part(file_path)
for body in Part.get_bodies():
    print(body.name)
```

---

## Installation

```bash
pip install nxopenkit
```

---

## Quick Start

```python
from nxopenkit import Part

part = Part.work_part()
print(part.name)
```

---

## Support

If you encounter any issues or have suggestions for improvements, please create an issue in the project repository.

[Issues](https://github.com/shashikushwaha/nxopenkit-docs/issues)

---

## Documentation

Browse the [Doxygen API Reference](doxygen-api.md).

```{toctree}
:maxdepth: 2
:caption: API Reference

doxygen-api
```

```{toctree}
:maxdepth: 1
:caption: Getting Started

Getting Started/installation
Getting Started/quickstart
Getting Started/working_with_parts
Getting Started/creating_geometry
Getting Started/feature_overview
Getting Started/modeling_batch_features
Getting Started/next_modeling_features
Getting Started/modeling_batch20_features
Getting Started/component
Getting Started/blend_corner_feature
Getting Started/block_feature
Getting Started/body
Getting Started/boolean_feature
Getting Started/bounded_plane_feature
Getting Started/chamfer_feature
Getting Started/coaxial_feature
Getting Started/composite_curve_feature
Getting Started/cone_feature
Getting Started/contour_rib_feature
Getting Started/coplanar_feature
Getting Started/cylinder_feature
Getting Started/datum_features
Getting Started/delete_face_feature
Getting Started/divide_curve_feature
Getting Started/draft_feature
Getting Started/edge_blend
Getting Started/extend_sheet_feature
Getting Started/extract_geometry_feature
Getting Started/extrude_feature
Getting Started/face_blend
Getting Started/face
Getting Started/geometry_inspection
Getting Started/hole
Getting Started/match_edge_feature
Getting Started/measurement
Getting Started/model_definition
Getting Started/mirror_body_feature
Getting Started/mirror_feature
Getting Started/move_face_feature
Getting Started/move_object_feature
Getting Started/n_sided_surface_feature
Getting Started/offset_curve_in_face_feature
Getting Started/offset_face_feature
Getting Started/offset_surface_feature
Getting Started/pattern_face_feature
Getting Started/pattern_feature
Getting Started/pattern_geometry_feature
Getting Started/point_feature
Getting Started/replace_face_feature
Getting Started/resize_blend_feature
Getting Started/resize_pattern_feature
Getting Started/revolve_feature
Getting Started/rib_feature
Getting Started/ruled_surface_feature
Getting Started/scale_body_feature
Getting Started/section_surface_feature
Getting Started/sew_feature
Getting Started/shell_feature
Getting Started/sketch
Getting Started/sketch_feature
Getting Started/sketch_on_path_feature
Getting Started/sphere_feature
Getting Started/split_body_feature
Getting Started/split_face_feature
Getting Started/export_step_feature
Getting Started/spline_feature
Getting Started/studio_surface_feature
Getting Started/styled_blend_feature
Getting Started/swept_feature
Getting Started/thicken_feature
Getting Started/thread_feature
Getting Started/through_curve_mesh_feature
Getting Started/through_curves_feature
Getting Started/trim_body
Getting Started/trim_sheet_feature
Getting Started/tube_feature
Getting Started/uf_manager
Getting Started/variable_offset_surface_feature
Getting Started/wave_assembly_features
```

```{toctree}
:maxdepth: 1
:caption: Project Information

README
release_notes
license
```

---

## License

NXOpenKit does not bypass Siemens NX licensing. NX-dependent functionality requires a valid Siemens NX license and any applicable NX Open or module entitlements. Users must comply with the applicable Siemens software license agreement and terms.

NXOpenKit is distributed under the MIT License. See the [MIT License](license.md) for details.
