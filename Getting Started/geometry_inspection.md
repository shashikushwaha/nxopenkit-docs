# Geometry inspection

Curves and edges provide `get_length()`. `Measurement.get_total_length(curves)`
sums their lengths and `Measurement.get_distance(a, b)` returns the minimum
distance. Lengths use part units.

```python
from nxopenkit import Part, Point3d, Measurement

edge = Part.get_edges()[0]
print(edge.get_vertices(), edge.get_faces(), edge.get_adjacent_edges())
print(Measurement.get_total_length([edge]))

line = Part.get_curves("MY_LINE")[0]  # Wrap as Line when the NX object is a line
```

`Line` exposes `get_start_point()`, `get_end_point()`, `get_direction()` and
`point_at_fraction(t)` for (0 <= t <= 1). `Point.distance_to` and
`Point.midpoint_to` accept a Point or Point3d. Midpoints are coordinate values.

```python
plane = Part.get_datum_planes()[0]
axis = Part.get_datum_axes()[0]
p = Point3d(10, 20, 30)
print(plane.origin, plane.normal, plane.signed_distance_to(p))
print(plane.project_point(p), axis.project_point(p), axis.distance_to_point(p))

csys = Part.get_datum_csys()[0]
local = csys.to_local(p)
print(csys.to_world(local))
```

Plane and axis projections use infinite geometry. Coordinate conversions use
model-space and local coordinates. Direction angles are in radians.
`Direction.is_parallel_to` includes opposite directions.

Features expose `children`, `get_bodies()`, `get_faces()`, `get_edges()` and
`get_error_messages()`. Use `Part.get_solid_bodies()` and
`Part.get_sheet_bodies()` to filter the active work part.
