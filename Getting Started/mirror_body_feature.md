# Mirror Body Feature

Mirrors bodies across an existing DatumPlane. Use associative=False for a nonassociative copy where NX supports it.

## Creation

Open an active NX work part and obtain the required NXOpenKit geometry
wrappers before using the following example.

```python
from nxopenkit import MirrorBodyFeature

feature = MirrorBodyFeature([body], datum_plane).commit_feature()
```

Length values use work-part units. Numerical dimensions accept NX expression
strings where applicable. NX validates the geometric feasibility during commit.

## Naming and editing

The feature receives a unique name and persistent `NXOPENKIT_ID` UUID.
Call `feature.naming("MY_FEATURE")` after committing to name the feature and
all its output entities. Omit the argument for an automatic name. The shared inspection API exposes editable feature expressions and
supported builder settings.

```python
snapshot = MirrorBodyFeature.get_properties(feature)
schema = MirrorBodyFeature.get_schema(feature)
print(snapshot["properties"])
```

Use the actual expression names and settings returned by inspection when
preparing a partial patch. See [Feature Overview](feature_overview.md) for
validation, preview, commit, rollback and agent tool examples.
