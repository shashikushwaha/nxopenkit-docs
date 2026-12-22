# Body inspection

```python
from nxopenkit import Part, Point3d

body = Part.get_bodies()[0]
print(body.get_body_type(), body.is_solid())
lo, hi = body.get_bounding_box()
print(body.contains_point(Point3d(0, 0, 0)))
planes = body.get_planar_faces()
cylinders = body.get_cylindrical_faces()
features = body.get_features()
```

Existing `body.get_faces` and `body.get_edges` remain properties.

## Mass and dimensions

```python
if body.is_solid():
    properties = body.get_mass_properties(accuracy=0.99)
    print(properties.volume, properties.surface_area)
    print(properties.mass, properties.centroid)
    print(properties.units.volume, properties.units.mass, properties.accuracy)
```

The result is a `MassPropertiesResult` with typed fields `volume`,
`surface_area`, `mass`, `centroid`, `units` and `accuracy`. The centroid is
a `Point3d`. The `MassPropertyUnits` structure provides `area`, `volume`,
`mass`, `length` and `weight` unit names. Existing indexing such as
`properties["volume"]` and `properties["units"]["volume"]` remains supported.

`get_volume()`, `get_surface_area()` and `get_center_of_gravity()` return
individual values. Mass and centroid depend on the NX body density.
Confirm material and density before using mass for engineering decisions.
The measurement uses part base units, listed in the result.

## Inspection

`get_hole_faces()` returns inward-facing cylindrical candidates. Recesses
and partial cylindrical walls can also match. Check feature data and depth
before identifying a candidate as a hole.

`get_distance_to(other)` returns a minimum-distance result with closest points.
`get_interference(other)` classifies two distinct solid bodies as
`interference`, `clear`, `contact` or `unknown`.
`check_validity()` returns the raw NX ValidateBody status for interpretation
with the installed NX documentation.

These operations inspect existing geometry. Bounding boxes can be conservative.
