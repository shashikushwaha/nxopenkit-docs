# Extract Geometry Feature

Use class factories to extract faces, bodies or face chains. Curve extraction
returns a CompositeCurveFeature builder using the native composite curve API.

## Creation

```python
from nxopenkit import ExtractGeometryFeature

face_feature = ExtractGeometryFeature.create_by_faces([face]).commit_feature()
body_feature = ExtractGeometryFeature.create_by_bodies([body]).commit_feature()
chain = ExtractGeometryFeature.create_by_face_chain(seed_face, faces).commit_feature()

adjacent = ExtractGeometryFeature.create_by_faces(
    [face], option=ExtractGeometryFeature.FaceOption.ADJACENT,
).commit_feature()
```

Face options include SINGLE, ADJACENT and ALL_BODY. Use the chain factory
for an explicit set of connected faces. Bodies can use
`separate_features=True` to request a feature per body.

```python
import NXOpen

curve_feature = (
    ExtractGeometryFeature.create_by_curves(curves)
    .join_curve(True)
    .commit_feature()
)
```

The curve factory accepts wrapped curves or edges. The join_curve method accepts True for General or False for No, or a
native composite curve JoinOption. Available values include No, Cubic,
Genernal and Quintic. Use the composite builder's settings() for curve options.

## Settings

```python
feature = (
    ExtractGeometryFeature.create_by_faces([face])
    .settings(associative=True, reverse_faces=True, delete_holes=False)
    .commit_feature()
)
```

Settings include associativity, timestamp fixation, hole removal, hiding
originals, face/body/seed reversal, interior edge traversal, tangent edge
angles, display inheritance, thread and group copying, surface type and angle
tolerance in degrees. Boolean options default to False except associative.
SurfaceType options are ORIGINAL, POLYNOMIAL_CUBIC and GENERAL_B_SURFACE.
NX determines which settings apply to the selected mode. Calling settings()
applies its defaults, including copy_threads=False.

The original constructor remains available for faces and bodies.

## Naming and editing

The feature receives a unique name and persistent `NXOPENKIT_ID` UUID.
Call `feature.naming("MY_FEATURE")` after committing to name the feature and
all its output entities. Omit the argument for an automatic name. The shared inspection API exposes editable feature expressions and
supported builder settings.

```python
snapshot = ExtractGeometryFeature.get_properties(feature)
schema = ExtractGeometryFeature.get_schema(feature)
print(snapshot["properties"])
```

Use the actual expression names and settings returned by inspection when
preparing a partial patch. See [Feature Overview](feature_overview.md) for
validation, preview, commit, rollback and agent tool examples.
