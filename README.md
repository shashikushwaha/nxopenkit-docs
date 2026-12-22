[✏️ Edit this page](https://github.com/shashikushwaha/nxopenkit-docs/blob/main/README.md)

# NXOpenKit

This repository contains documentation for NXOpenKit.

The NXOpenKit source code is maintained separately and is not included in this repository.

**A Python toolkit for working with Siemens NX through the NX Open API.**

NXOpenKit provides lightweight Python wrappers for common NX objects and feature workflows. It does not replace NX Open or Siemens NX; instead, it makes tasks such as querying parts and creating geometry easier to read and reuse.

## Highlights

- Python wrapper objects for parts, bodies, faces, edges, points, curves, and datum geometry
- Feature classes for block, cylinder, sphere, extrude, revolve, Boolean, datum, and point geometry
- Fluent feature configuration and `commit_feature()` workflows
- Direct access to native NXOpen objects through `to_nx`
- Direct access to the underlying NXOpen builder through `nx_builder`
- Support for interactive NX scripting and standalone batch processing

## Why NXOpenKit?

NX Open may require several low-level setup steps for basic modeling operations. NXOpenKit keeps the NX workflow familiar while reducing repetitive setup.

```python
from nxopenkit import BlockFeature, Point

origin = Point.create_from_coordinates(0, 0, 0)

block_feature = BlockFeature.create_by_origin_lengths(
    origin,
    xc_length=100,
    yc_length=60,
    zc_length=40,
).commit_feature()
```

For advanced NX functionality, access the underlying NXOpen builder or committed native object:

```python
block = BlockFeature.create_by_origin_lengths(
    origin,
    xc_length=100,
    yc_length=60,
    zc_length=40,
)

nx_builder = block.nx_builder

feature = block.commit_feature()
nx_feature = feature.to_nx
```

## Requirements

- Any Siemens NX version using Python 3.6 or later, subject to package compatibility
- Python 3.8 or later for the current NXOpenKit package
- A licensed Siemens NX installation
- NX Open Python support
- The `UGII_BASE_DIR` environment variable set to the Siemens NX installation directory

`UGII_BASE_DIR` is typically the NX base directory, for example `C:\Program Files\Siemens\NX`.

```powershell
$env:UGII_BASE_DIR="C:\Program Files\Siemens\NX"
```

## Installation

Create a Python environment compatible with your Siemens NX installation, activate it, and install the package:

```powershell
conda create -n nxopenkit python=3.8
conda activate nxopenkit
pip install nxopenkit
```

The package must be run with NX Open libraries available. For interactive NX setup, follow the [Quick Start guide](<Getting Started/quickstart.md>).

## Quick Start

### Batch Mode: Open a Part

```python
from nxopenkit import Part

part = Part.open_part(r"C:\Models\sample.prt")

print(part.name)

for body in Part.get_bodies():
    print(body.name)

Part.save_as(r"C:\Models\sample_output.prt")
Part.close_all()
```

### Interactive Mode: Query the Active Work Part

```python
from nxopenkit import Part

part = Part.work_part()

print(part.name)
print("Bodies:", len(Part.get_bodies()))
print("Faces:", len(Part.get_faces()))
print("Features:", len(Part.get_features()))
```

---

## Documentation

The documentation is included in the repository under `docs/`.

- [Installation](<Getting Started/installation.md>)
- [Quick Start](<Getting Started/quickstart.md>)
- [Working with Parts](<Getting Started/working_with_parts.md>)
- [Creating Geometry](<Getting Started/creating_geometry.md>)
- [Feature Overview](<Getting Started/feature_overview.md>)
- [Block Feature](<Getting Started/block_feature.md>)
- [Cylinder Feature](<Getting Started/cylinder_feature.md>)
- [Sphere Feature](<Getting Started/sphere_feature.md>)
- [Extrude Feature](<Getting Started/extrude_feature.md>)
- [Revolve Feature](<Getting Started/revolve_feature.md>)
- [Boolean Feature](<Getting Started/boolean_feature.md>)
- [Datum Features](<Getting Started/datum_features.md>)
- [Point Feature](<Getting Started/point_feature.md>)
- [Measurement](<Getting Started/measurement.md>)
- [UF Manager](<Getting Started/uf_manager.md>)

## Public API Examples

### Create a Point

```python
from nxopenkit import Point

point = Point.create_from_coordinates(100, 50, 25)
nx_point = point.to_nx
```

### Create a Datum Axis

```python
from nxopenkit import DatumAxisFeature

axis = DatumAxisFeature.create_along_z_direction()
feature = axis.commit_feature()
```

### Create an Extrusion

```python
from nxopenkit import ExtrudeFeature, Part, Vector3d

profiles = Part.get_curves("PROFILE*")

feature = (
    ExtrudeFeature.create_extrude(
        profiles,
        start_distance=0,
        end_distance=50,
        direction=Vector3d(0, 0, 1),
    )
    .commit_feature()
)
```

## Project Status

NXOpenKit is under active development. Feature coverage and public APIs may change while the package moves toward a stable release.

## Contributing

Contributions are welcome. Please include tests or documentation updates when changing public behavior.

Before submitting changes:

```powershell
pytest
```

Build the documentation from the `docs` directory:

```powershell
python -m sphinx -b html . _build/html
```

---

## Disclaimer

NXOpenKit does not bypass Siemens NX licensing or provide Siemens licenses. To use NX-dependent functionality, you must have a valid Siemens NX license and any additional NX Open or module entitlements required for your use. You are responsible for complying with the applicable Siemens software license agreement and terms.


NXOpenKit is an independent open-source project and is not affiliated with, endorsed by, or maintained by Siemens Digital Industries Software.

Siemens NX and NX Open are trademarks of Siemens Digital Industries Software or their respective owners.

---

## Vision

NXOpenKit aims to become the easiest and most productive way to automate Siemens NX with Python.

Our mission is simple:

> Focus on engineering problems, not NXOpen boilerplate.

---

## License

NXOpenKit is licensed under the MIT License. See the LICENSE file included with the package distribution for details.

---

# Write less NXOpen. Build more with NXOpenKit.
