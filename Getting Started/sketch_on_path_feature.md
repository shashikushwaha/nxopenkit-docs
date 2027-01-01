# Sketch on Path Feature

`SketchOnPathFeature` places a sketch plane along a path. Supply a sequence
of connected curves. This example places the plane halfway along the path,
normal to the local tangent.

```python
from nxopenkit import SketchOnPathFeature

with SketchOnPathFeature.create_by_path([path_curve]) as builder:
    sketch = builder.location(50).orientation(mode="NormalToPath").commit_sketch()
```

## Location and orientation

- `location(value)` accepts a percentage from 0 to 100. Use `percent=False`
  for a distance in work-part units and `flipped=True` to reverse the location.
- `orientation()` sets the plane using `PlaneOrientation`. Use `axis` to
  supply a wrapped `Direction` for a vector or axis mode. The flags
  `reverse_axis` and `reverse_normal` control the two directions separately.
- `sketch_orientation()` sets the sketch axes using `SketchOrientation`.
  Supply an orienting `face` or a `reference_axis` where the mode requires it.

Both orientation methods accept their enum or its NX string value. An
unknown name raises `ValueError`. `commit_sketch()` returns a `Sketch`.
Use the [sketch feature](sketch_feature.md) tools to inspect and edit its
driving expressions.
