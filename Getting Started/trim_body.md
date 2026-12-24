# Trim Body Feature

`TrimBodyFeature` trims a body using a face, datum plane or a plane defined by an origin and normal. Open the intended NX work part first. The tool must intersect the target body in a way NX can trim.

## Trim with a face

```python
from nxopenkit import Part, TrimBodyFeature

body = Part.get_bodies("TARGET*")[0]
face = Part.get_faces("TRIM_FACE*")[0]

trim = TrimBodyFeature.create_by_face(body, face)
feature = trim.commit_feature()
```

Replace the name patterns with names in your model. The face can also come from an existing feature's faces.

## Trim with a datum plane

Use an existing datum plane from the work part

```python
from nxopenkit import Part, TrimBodyFeature

body = Part.get_bodies("TARGET*")[0]
plane = Part.get_datum_planes("TRIM_PLANE*")[0]
trim = TrimBodyFeature.create_by_datum_plane(body, plane)
feature = trim.commit_feature()
```

You can also create the datum plane first. `get_datum_planes()` returns the plane wrapper from the committed datum feature.

```python
from nxopenkit import DatumPlaneFeature, Part, Point3d, TrimBodyFeature, Vector3d

body = Part.get_bodies("TARGET*")[0]
plane_feature = DatumPlaneFeature.create_along_vector(
    Point3d(0, 0, 15), Vector3d(0, 0, 1),
).commit_feature()
plane = plane_feature.get_datum_planes()[0]

feature = TrimBodyFeature.create_by_datum_plane(body, plane).commit_feature()
```

Choose an origin that places the plane through the target body. The datum plane remains in the model after trimming.

## Trim with an origin and normal

Use NXOpenKit's `Point3d` and `Vector3d` to define a temporary plane. The normal must be nonzero and is normalized by the feature wrapper.

```python
from nxopenkit import Point3d, Vector3d

origin = Point3d(0, 0, 15)
normal = Vector3d(0, 0, 1)
trim = TrimBodyFeature.create_by_plane(body, origin, normal)
feature = trim.commit_feature()
```

The origin and normal use the work part's coordinate system. The origin uses the part's units. The temporary plane is released with the builder.

## Settings

`settings()` accepts a positive modeling tolerance and an optional direction reversal. Use reversal to keep the opposite side of the trim where the tool supports it.

```python
feature = (
    TrimBodyFeature.create_by_face(body, face)
    .settings(tolerance=0.01, reverse_direction=True)
    .commit_feature()
)
```

Tolerance uses the active part's units. Omitted settings retain their current values. These examples are alternatives, so choose a tool and target appropriate for your model.

| Setting | Meaning |
| --- | --- |
| `tolerance` | Positive, finite modeling tolerance |
| `reverse_direction` | `True` to reverse the trim direction, `False` to use the original direction |

## Cleanup

`commit_feature()` returns a `Feature` wrapper. The temporary plane and builder are released after a successful commit.

Use a context manager or call `destroy()` if you abandon an uncommitted builder.

```python
with TrimBodyFeature.create_by_face(body, face) as trim:
    feature = trim.commit_feature()
```

See [Feature Overview](feature_overview.md) for the general workflow.


## Feature naming

A newly committed feature receives an available name such as `TRIM_BODY_001`
and a persistent UUID stored in its `NXOPENKIT_ID` string attribute.

Call `naming()` on the committed `Feature` to name it and all its output entities.

```python
feature = builder.commit_feature().naming("TRIMMED_BASE")
print(feature.name)
```

Associated bodies, faces, edges and other outputs receive names based on the
feature name. Existing names are replaced and existing IDs are preserved.
Duplicate feature names fail without removing the committed feature.

See [automatic feature naming](feature_overview.md#automatic-feature-naming)
for available naming options.

## Existing feature inspection and editing

Use the shared [feature inspection and editing API](feature_overview.md#inspect-and-edit-existing-features) to read the existing feature's expressions and supported settings as JSON, validate a partial patch, preview and commit changes. Use the inspected expression names and schema to determine which values are editable.
