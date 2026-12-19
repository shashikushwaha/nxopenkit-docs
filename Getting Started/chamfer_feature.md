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
