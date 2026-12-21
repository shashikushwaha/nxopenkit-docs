# Face inspection

Face inspection reads the existing NX geometry. It does not create points or directions.

```python
from nxopenkit import Part

face = Part.get_faces()[0]
print(face.get_face_type(), face.get_area(), face.get_perimeter())
minimum, maximum = face.get_bounding_box()
point, normal = face.get_surface_properties(0.5, 0.5)
neighbors = face.get_adjacent_faces()
features = face.get_features()
```

Areas use squared part length units. Lengths and bounding coordinates use
the part's base length units. NX bounding boxes may be conservative.
Area and perimeter accept an accuracy argument between 0 and 1.

`get_normal(u, v)` and `get_point_at_uv(u, v)` use normalized parameters
from 0 to 1 over the underlying surface's UV range. A UV sample can lie
outside the trimmed face. Normals vary across curved surfaces.

```python
if face.is_cylindrical():
    radius = face.get_radius()
    axis_point, axis_direction = face.get_cylinder_axis()
elif face.get_face_type() == "spherical":
    center = face.get_center()
```

`get_distance_to(other)` returns the minimum distance and closest points
through `Measurement.get_minimum_dist`.

For planar faces, `get_boundary_loops(tolerance=0.001)` groups edges by
endpoint connectivity. Groups have no guaranteed edge order or outer/inner
classification. Periodic faces are unsupported. For complex or touching
boundaries, use NX topology inspection to confirm the loops.
