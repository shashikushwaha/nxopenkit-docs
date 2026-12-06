[✏️ Edit this page](https://github.com/shashikushwaha/nxopenkit-docs/blob/main/doxygen/mainpage.md)

# NXOpenKit API Reference

NXOpenKit provides a Python interface for automating Siemens NX. This reference documents the package's public classes, methods, and types.

## API Areas

- **Core**: Work with NX parts, geometry, objects, and measurements.
- **Features**: Create and modify geometry with feature builders such as blocks, cylinders, extrusions, and revolutions.
- **Maths**: Use NXOpenKit's 3D points, vectors, and matrices.

## Getting Started

NXOpenKit requires a Siemens NX installation and an NX-compatible Python environment. A basic workflow starts by accessing the active work part:

```python
from nxopenkit import Part

part = Part.work_part()
print(part.name)
```

Use the navigation tree to browse the documented modules and their APIs.
