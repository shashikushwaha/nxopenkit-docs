# Rib Feature

Creates a symmetric rib with perpendicular or parallel walls from an open sketch section and target body. Ensure the profile and rib direction allow the rib to intersect the target.

## Creation

Open an active NX work part and obtain the required NXOpenKit geometry
wrappers before using the following example.

```python
from nxopenkit import RibFeature

feature = (
    RibFeature.create_by_profile(target_body, profile_curves, 2, parallel_to_section=True)
    .walls(2, option=RibFeature.WallOption.SYMMETRIC)
    .cap(offset=0)
    .draft()
    .commit_feature()
)
```

## Walls, cap and draft

`walls(thickness, option=..., reverse_direction=False)` sets thickness and
symmetric or asymmetric wall offset. Asymmetric mode uses the thickness on
one side of the section. Reverse the thickness direction to change sides.

`cap(option=RibFeature.CapOption.SECTION, faces=(), offset=0,
reverse_offset=False)` uses the section as the cap. For a selected cap use
`CapOption.SELECTED` and supply wrapped faces or a datum plane through
`faces`. Offset uses work-part units and accepts NX expressions.

`draft(angle)` drafts from the cap using degrees. Calling `draft()` disables
draft. These methods return the builder for chaining. NX validates geometric
feasibility at commit. The original constructor remains available.

## Naming and editing

The feature receives a unique name and persistent `NXOPENKIT_ID` UUID.
Call `feature.naming("MY_FEATURE")` after committing to name the feature and
all its output entities. Omit the argument for an automatic name. The shared inspection API exposes editable feature expressions and
supported builder settings.

```python
snapshot = RibFeature.get_properties(feature)
schema = RibFeature.get_schema(feature)
print(snapshot["properties"])
```

Use the actual expression names and settings returned by inspection when
preparing a partial patch. See [Feature Overview](feature_overview.md) for
validation, preview, commit, rollback and agent tool examples.
