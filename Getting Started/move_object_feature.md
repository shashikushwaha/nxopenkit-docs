# Move Object Feature

`MoveObjectFeature` moves or copies selected objects. This example keeps
the original body and creates one copy 25 work-part units along X.

```python
from nxopenkit import MoveObjectFeature, Point3d, Vector3d

with MoveObjectFeature.create_by_objects([body]) as builder:
    builder.translate(Point3d(0, 0, 0), Vector3d(1, 0, 0), 25)
    feature = builder.result(copies=1).commit_feature()
```

## Motion

| Method | Inputs |
| --- | --- |
| `translate(origin, vector, distance)` | A `Point3d`, a `Vector3d` and a distance. |
| `rotate(origin, axis, angle)` | A `Point3d`, a `Vector3d` and an angle in degrees. |
| `delta(x, y, z)` | Three displacements in work-part units. |
| `between_points(start, end)` | Two wrapped `Point` objects. |
| `coordinate_systems(source, target)` | Source and target `CoordinateSystem` wrappers. |

## Result

`result(copies=0)` moves the original. A positive integer creates that
many copies. Use `trace_lines=True` to request trace lines.

`commit_feature()` requires `associative=True` and `move_parents=False`.
The wrapper calls NX's `Commit()` internally. If NX returns bodies, the
wrapper uses feature tags to identify the new Move Object feature.
