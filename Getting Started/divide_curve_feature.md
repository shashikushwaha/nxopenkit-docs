# Divide Curve Feature

`DivideCurveFeature` splits a curve into separate pieces. For example, a
straight line 20 units long produces four lines of length 5 here.

```python
from nxopenkit import DivideCurveFeature

with DivideCurveFeature.create_by_curve(curve) as builder:
    pieces = builder.equal_segments(4).commit_curves()
```

## Division methods

| Method | Where NX divides the curve |
| --- | --- |
| `equal_segments(count)` | Equal arc lengths. Use `by_length=False` for equal parameter intervals. The count must be an integer of at least two. |
| `at_length(length, from_end=False)` | At an arc length in work-part units, measured from the selected end. |
| `at_corners()` or `at_knots()` | At corners or knot points of the source curve. |
| `at_points(points, knots=False)` | At selected corner points, or knot points with `knots=True`. |
| `at_curves(curves)` | At intersections with the bounding curves. |

NX treats this operation as non-associative. `commit_curves()` returns the
native NX output objects and raises `ValueError` if NX returns no pieces.
There is no feature to edit. Calling `commit_feature()` raises `RuntimeError`.
