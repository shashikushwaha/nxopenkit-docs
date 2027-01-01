# Coplanar Feature

`CoplanarFeature` moves a planar face onto the plane of a stationary face.
Pass the moving face first. The second face provides the reference.

```python
from nxopenkit import CoplanarFeature

with CoplanarFeature.create_by_faces(moving, stationary) as builder:
    builder.overflow(CoplanarFeature.OverflowBehavior.AUTOMATIC)
    feature = builder.commit_feature()
```

## Face recognition and overflow

`recognize(near=True)` finds nearby coplanar faces. Use `near=False`
for distant faces. `overflow()` controls how NX extends faces when the
change reaches adjacent geometry. Choose `AUTOMATIC`, `EXTEND_CAP_FACE`,
`EXTEND_CHANGE_FACE` or `EXTEND_INCIDENT_FACE` from `OverflowBehavior`.
The corresponding NX string values also work. Unknown names raise `ValueError`.

Use `patching(enabled=True)` to enable a patch solution. The optional
`surface_file` and `surrounding_file` arguments specify the patch files.

## Check the result

Check that the face normals are parallel and that a point on the moved
face lies in the stationary plane within the modeling tolerance.
