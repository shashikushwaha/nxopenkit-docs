# Chamfer Feature

`ChamferFeature` creates chamfers on selected NXOpenKit `Edge` wrappers in
the active work part. Dimensions use the part's units. Values may be numbers
or NX expression strings.

## Symmetric chamfer

```python
from nxopenkit import ChamferFeature

with ChamferFeature.create_by_edges(edges, offset=3) as chamfer:
    feature = chamfer.commit_feature()
```

## Two offsets

```python
with ChamferFeature.create_by_two_offsets(
    edges, first_offset=3, second_offset=5, reverse_offsets=True
) as chamfer:
    feature = chamfer.commit_feature()
```

Set `reverse_offsets=True` to switch the offset direction. The appropriate
direction depends on the adjacent faces.

## Offset and angle

```python
with ChamferFeature.create_by_offset_and_angle(edges, offset=3, angle=45) as chamfer:
    chamfer.settings(tolerance=0.01)
    feature = chamfer.commit_feature()
```

The angle uses the NX part's angular units. Use `method=ChamferMethod.FACES_AND_TRIM`
for NX's free-form offset method. The default is
`ChamferMethod.EDGES_ALONG_FACES`. Import `ChamferMethod` from `nxopenkit`.
NX determines whether the selected geometry supports the chosen method.

Each factory requires a nonempty sequence of edges. The context manager
releases the NX builder when it exits. `commit_feature()` returns a
`Feature` wrapper.


## Feature naming

A newly committed feature receives an available name such as `CHAMFER_001`
and a persistent UUID stored in its `NXOPENKIT_ID` string attribute.

Call `naming()` on the committed `Feature` to name it and all its output entities.

```python
feature = builder.commit_feature().naming("EDGE_CHAMFER")
print(feature.name)
```

Associated bodies, faces, edges and other outputs receive names based on the
feature name. Existing names are replaced and existing IDs are preserved.
Duplicate feature names fail without removing the committed feature.

See [automatic feature naming](feature_overview.md#automatic-feature-naming)
for available naming options.

## Existing feature inspection and editing

Use the shared [feature inspection and editing API](feature_overview.md#inspect-and-edit-existing-features) to read the existing feature's expressions and supported settings as JSON, validate a partial patch, preview and commit changes. Use the inspected expression names and schema to determine which values are editable.
