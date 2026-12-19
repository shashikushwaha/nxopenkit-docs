# Sketch feature

Create an in-place sketch from an NXOpenKit coordinate system.

```python
from nxopenkit import CoordinateSystem, Point3d, Vector3d, SketchFeature

csys = CoordinateSystem.create_by_xy_vector(
    Point3d(0, 0, 0), Vector3d(1, 0, 0), Vector3d(0, 1, 0)
)
with SketchFeature(csys) as builder:
    sketch = builder.commit_sketch()
```

The coordinate system defines the sketch plane and axes. The active NX
builder is available through `nx_builder` before commit. This creates an
empty sketch. Use the [Sketch guide](sketch.md) for geometry creation,
editing, activation and constraints.

## Plane and face

```python
from nxopenkit import SketchFeature, Point3d, Vector3d

with SketchFeature.create_by_plane(
    Point3d(0, 0, 0), Vector3d(0, 0, 1),
    origin=Point3d(10, 20, 0), reverse_direction=True,
) as builder:
    sketch = builder.commit_sketch()
```

For a planar face, pass an NXOpenKit `Face`.

```python
with SketchFeature.create_by_face(face, origin=point, reverse_direction=False) as builder:
    sketch = builder.commit_sketch()
```

The origin may be a wrapped `Point` or a `Point3d`. Omit it to use NX's
default. Choose an origin on the sketch plane. Reverse direction flips the
plane normal. Points created from coordinates remain in the part because
the sketch can reference them.

A datum plane can also be selected.

```python
with SketchFeature.create_by_datumplane(
    datum_plane, origin=point, reverse_direction=True
) as builder:
    sketch = builder.commit_sketch()
```
