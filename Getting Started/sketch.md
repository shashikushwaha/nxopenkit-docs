# Sketch

A `Sketch` is returned by `SketchFeature.commit_sketch()`. See
[Sketch feature](sketch_feature.md) for creating sketches on coordinate systems,
planes, datum planes and faces.

## Grouped sketch methods

Direct and grouped methods operate on the same sketch. Existing scripts can
continue to call methods directly. Use the grouped forms to browse related
operations in an editor.

| Direct method | Grouped equivalent |
| --- | --- |
| `sketch.create_line(a, b)` | `sketch.geometry.create_line(a, b)` |
| `sketch.constrain_horizontal(line)` | `sketch.constraints.constrain_horizontal(line)` |
| `sketch.dimension_length(line, label, 25)` | `sketch.dimensions.dimension_length(line, label, 25)` |
| `sketch.get_profile_area(lines)` | `sketch.profiles.get_profile_area(lines)` |
| `sketch.trim(curves, boundaries)` | `sketch.operations.trim(curves, boundaries)` |

Activate the sketch before editing. The grouped methods use the same
coordinates, units and update rules as the direct methods.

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

### Check constraint status

With the sketch active, call `sketch.is_fully_constrained()` for a boolean
and `sketch.degrees_of_freedom()` for the remaining degrees of freedom.
NX calculates the status each time. Only the well-constrained status returns
`True`; over-constrained and conflicting sketches return `False`.
NX recommends disabling Work Region when checking status.
Use `sketch.constrain_fully_fixed(line)` to fix a curve and its vertices.
`constrain_fixed()` may leave vertex degrees of freedom.

## Inspecting profiles

Use `get_profile()` to retrieve sketch curves. It includes construction curves,
so pass an explicit list to the analysis methods when the sketch contains them.
Profile analysis currently supports straight lines in the sketch plane. Arcs and
splines raise `ValueError` during analysis. Select those separately until curved
profile analysis is available.

```python
from nxopenkit import Point3d

sketch.activate()
try:
    pts = [Point3d(0, 0, 0), Point3d(10, 0, 0),
           Point3d(10, 5, 0), Point3d(0, 5, 0)]
    lines = [sketch.create_line(pts[i], pts[(i+1) % 4]) for i in range(4)]
    report = sketch.validate_profile(lines, tolerance=0.001)
    if report["valid"]:
        loops = sketch.get_profile_loops(lines)
        print(sketch.get_profile_area(lines))       # 50, square part units
        print(sketch.get_profile_perimeter(lines))  # 30, part units
    else:
        print(report["issues"])
finally:
    sketch.deactivate()
```

Validation checks endpoint gaps, branching and line intersections. Loops are
ordered by connectivity, with each curve retaining its original direction.
Nested loops contribute holes to the area. For extrusion, flatten the desired
loops into the curve list accepted by `ExtrudeFeature.create_extrude()`.

`get_geometry_by_name(name)` returns matching sketch objects.
`get_constraints()` and `get_dimensions()` return wrapped NX constraints.
`get_plane()` returns the model-space origin and X, Y and normal axes.
`get_constraint_status()` returns the NX status, remaining degrees of freedom
and the fully constrained flag. Status calculation requires an active sketch.

## Dimensions

Dimension methods accept a label location in absolute coordinates and a
numeric value or NX expression string. Lengths use the part's base length
unit. Numeric angles use degrees and are converted to NX base radians.
Angular expression strings use NX base radians directly. Dimensions are driving by default.
Use `reference=True` for supported reference dimensions.

```python
from nxopenkit import Point3d, SketchVertex

sketch.activate()
try:
    line = sketch.create_line(Point3d(0, 0, 0), Point3d(10, 5, 0))
    sketch.dimension_horizontal(
        line, line, Point3d(5, -5, 0), 10,
        first_vertex=SketchVertex.START, second_vertex=SketchVertex.END,
    )
finally:
    sketch.deactivate()
```

Available methods include `dimension_length`, `dimension_horizontal`,
`dimension_vertical`, `dimension_angle`, `dimension_radius`,
`dimension_diameter`, and `dimension_perimeter`. Use `dimension_between`
for a distance between selected geometry or vertices. Perimeter dimensions
support driving mode only. Avoid adding conflicting driving dimensions.

### Point-to-point and perpendicular dimensions

```python
sketch.dimension_point_to_point(p1, p2, Point3d(2, 6, 0), 5)
sketch.dimension_perpendicular(line, point, Point3d(7, 2, 0), 4)
sketch.dimension_cylindrical(circle, Point3d(8, 8, 0), 10)
```

Point-to-point accepts point wrappers or curve vertices using `first_vertex`
and `second_vertex`. Perpendicular measures the point-to-line distance.
Cylindrical uses a circle's diameter as the cross-section dimension. NX
sketch dimensions do not expose a separate cylindrical dimension type.

### Checking driving dimensions

Measure the geometry after changing a driving expression. NX perimeter
constraints may have no visible annotation. The perimeter origin may be ignored
by NX. Use the associated expression to inspect or change the driving value.

```python
import math
import NXOpen
from nxopenkit import Point3d

sketch.activate()
try:
    a = sketch.create_line(Point3d(0, 0, 0), Point3d(10, 0, 0))
    b = sketch.create_line(Point3d(0, 0, 0), Point3d(0, 10, 0))
    dimension = sketch.dimension_angle(a, b, Point3d(4, 4, 0), 90)
    # Numeric API input is degrees. NX expression formulas use radians.
    session = NXOpen.Session.GetSession()
    mark = session.SetUndoMark(NXOpen.Session.MarkVisibility.Invisible, "Edit angle")
    try:
        dimension.to_nx.AssociatedExpression.SetFormula(str(math.radians(60)))
        sketch.to_nx.LocalUpdate()
        session.UpdateManager.DoUpdate(mark)
        sketch.to_nx.Update()
    finally:
        session.DeleteUndoMark(mark, None)
finally:
    sketch.deactivate()
```

When updating an expression through NX directly, run the NX update manager
as needed to solve dependent geometry. The NX integration tests measure line
lengths with vector magnitudes, angles with dot and cross products, and
point-to-line distances with the cross product divided by line length.
For perimeter, the test sums the lengths of the selected lines.
