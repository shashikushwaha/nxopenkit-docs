# Sketch

A `Sketch` is returned by `SketchFeature.commit_sketch()`. See
[Sketch feature](sketch_feature.md) for creating sketches on coordinate systems,
planes, datum planes and faces.

## Activate and map points

```python
from nxopenkit import Point3d, Vector3d, SketchVertex

sketch.activate()
try:
    local = sketch.map_point(Point3d(10, 20, 5))
    # local.x, local.y and local.z are measured from the sketch origin.
finally:
    sketch.deactivate()
```

`activate(reorient=True)` and `deactivate(reorient=True)` control view
reorientation. Deactivation updates the model. Geometry creation methods
accept absolute `Point3d` coordinates and project them onto the sketch plane.

## Create geometry

With the sketch active:

```python
sketch.activate()
try:
    line = sketch.create_line(Point3d(0, 0, 0), Point3d(20, 0, 0))
    point = sketch.create_point(Point3d(5, 5, 0))
    circle = sketch.create_circle(Point3d(10, 10, 0), 4)
    arc = sketch.create_arc(Point3d(30, 10, 0), 5, 0, 1.5707963268)
    spline = sketch.create_spline([
        Point3d(0, 20, 0), Point3d(10, 25, 0),
        Point3d(20, 20, 0), Point3d(30, 25, 0),
    ])
finally:
    sketch.deactivate()
```

Arc angles are in radians. Radius and coordinates use part length units.
The spline uses a Studio Spline and includes it in the sketch. Its returned
curve wraps the source spline.

## Edit geometry

Use sketch curves and boundary objects returned by NXOpenKit. Examples below
assume an active sketch and suitable intersecting geometry.

| Method | Use |
| --- | --- |
| `create_fillet(first, second, first_hint, second_hint, radius, trim=True, dimension=False)` | Round two curves. Hint points identify the intended sides. |
| `chamfer(first, second, distance, second_distance=None)` | Chamfer two curves. Omit the second distance for equal offsets. |
| `trim(curves, boundaries=(), extend_boundary=False)` | Quick-trim selected curves at boundaries. |
| `extend(curves, boundaries=(), extend_boundary=False)` | Extend selected curves to boundaries. |
| `corner(first, second)` | Join two curves at a corner. |
| `offset(curves, distance, copies=1, symmetric=False)` | Offset a connected chain. |
| `mirror(curves, mirror_line)` | Mirror curves about a sketch line. |
| `pattern(curves, direction, count, pitch)` | Create a linear pattern using a `Vector3d`. |
| `include(objects)` | Include external geometry in the active sketch. |

```python
sketch.activate()
try:
    a = sketch.create_line(Point3d(0, 0, 0), Point3d(20, 0, 0))
    b = sketch.create_line(Point3d(0, 0, 0), Point3d(0, 20, 0))
    rounded = sketch.create_fillet(a, b, Point3d(10, 0, 0), Point3d(0, 10, 0), 3)
finally:
    sketch.deactivate()
```

Editing operations may modify input geometry. NX determines whether the
selected curves and boundaries form a valid operation.

## Geometric constraints

| Method | Inputs |
| --- | --- |
| `constrain_horizontal`, `constrain_vertical` | One line |
| `constrain_fixed` | One geometry object |
| `constrain_parallel`, `constrain_perpendicular`, `constrain_collinear`, `constrain_equal_length` | Two lines |
| `constrain_equal_radius`, `constrain_concentric` | Two arcs or circles |
| `constrain_coincident` | Two objects and their `SketchVertex` values |
| `constrain_tangent` | Two curves and two hint points |

```python
sketch.activate()
try:
    a = sketch.create_line(Point3d(0, 0, 0), Point3d(10, 0, 0))
    b = sketch.create_line(Point3d(10, 0, 0), Point3d(10, 10, 0))
    sketch.constrain_horizontal(a)
    sketch.constrain_vertical(b)
    sketch.constrain_coincident(a, b, SketchVertex.END, SketchVertex.START)
finally:
    sketch.deactivate()
```

`SketchVertex` provides `WHOLE`, `START`, `END`, `CENTER` and `MIDPOINT`.
Choose a vertex appropriate to the geometry. Avoid redundant constraints
when the sketch already has inferred or explicit constraints.
