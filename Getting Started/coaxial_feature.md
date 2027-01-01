# Coaxial Feature

`CoaxialFeature` aligns the axis of a moving cylindrical face with the axis of a stationary cylindrical face.
Pass the moving face first. The second face provides the reference.

```python
from nxopenkit import CoaxialFeature

with CoaxialFeature.create_by_faces(moving, stationary) as builder:
    builder.overflow(CoaxialFeature.OverflowBehavior.AUTOMATIC)
    feature = builder.commit_feature()
```

## Face recognition and overflow

`recognize(near=True)` finds nearby coaxial faces. Use `near=False`
for distant faces. `overflow()` controls how NX extends faces when the
change reaches adjacent geometry. Choose `AUTOMATIC`, `EXTEND_CAP_FACE`,
`EXTEND_CHANGE_FACE` or `EXTEND_INCIDENT_FACE` from `OverflowBehavior`.
The corresponding NX string values also work. Unknown names raise `ValueError`.

Use `patching(enabled=True)` to enable a patch solution. The optional
`surface_file` and `surrounding_file` arguments specify the patch files.

## Check the result

Check both axes with `get_cylinder_axis()`. Their directions should be
parallel and the distance between the two axis lines should be zero
within the modeling tolerance.
