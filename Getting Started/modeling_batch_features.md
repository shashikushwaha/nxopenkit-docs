# Additional modeling builders

Import these classes from `nxopenkit`. Configure the builder, chain optional methods and call `commit_feature()`. Use a `with` block when configuring a builder to ensure cleanup. Lengths and tolerances use work-part units. Angles use degrees.

| Feature | Factory and options |
| --- | --- |
| Trim curve | `TrimCurveFeature.create_by_boundary(curves, boundary)` accepts a curve, edge or datum plane. Use `settings(keep=True, extend=False)` and `select_region(Point3d(...))`. |
| Section curve | `SectionCurveFeature.create_by_planes(geometry, planes)` sections faces or bodies with datum planes. `settings` controls associativity, grouping and point output. |
| Fit curve | `FitCurveFeature.create_by_points(points, fit_type=FitCurveFeature.FitType.SPLINE)` supports spline, line, circle and ellipse fits. Set degree, segments, closure and tolerance with `settings`. |
| Isoparametric curve | `IsoparametricCurveFeature.create_by_face(face, direction=..., number=...)` supports U, V or both. `settings` controls associativity and reversal. |
| Law curve | `LawCurveFeature.create_by_coordinates(csys, x, y, z)` sets constant coordinates. Chain `linear_law("x", start, end)` or use y or z to define a varying coordinate. |
| Divide face | `DivideFaceFeature.create_by_tools(faces, tools)` uses the same builder as SplitFaceFeature. Chain `settings` and `projection`. |
| Delete edge | `DeleteEdgeFeature.create_by_edges(edges)` removes selected edges. |
| Untrim | `UntrimFeature.create_by_faces(faces)` restores underlying surfaces. `settings` controls associativity and hiding originals. |
| Patch | `PatchFeature.create_by_bodies(target, tool, seed_face)` uses a tool sheet and seed face. `settings` controls direction, hole patch and tolerance. |
| Patch openings | `PatchOpeningsFeature.create_by_edges(openings, faces)` uses closed edge loops and surrounding faces. `settings` controls tolerance and sewing. |
| Fit surface | `FitSurfaceFeature.create_by_targets(targets, fit_type=...)` expects NX point-set or other supported target features. Choose freeform, plane, cylinder, cone or sphere. `settings` controls output and smoothing. |
| Law extension | `LawExtensionFeature.create_by_faces(profile, faces, length)` extends a profile on sewable faces using a constant length. `settings` controls normal reversal, merging and laydown. |
| Replace feature | `ReplaceFeature.create_by_features(original, replacement)` replaces an existing feature. `settings` controls copying, deletion and mapping tolerance. This is an operation on existing features and does not support `edit()`. |
| Emboss | `EmbossFeature.create_by_curves(curves, target_face, distance, convexity=...)` supports above and below. Supply closed profile curves. `settings` controls tolerance. |
| Wrap | `WrapFeature.create_by_faces(curves, faces, plane=..., unwrap=False)` accepts a datum plane or planar face. `settings` controls associativity and cut-line angle. |

## Example

```python
from nxopenkit import DivideFaceFeature

with DivideFaceFeature.create_by_tools([face], [curve]) as builder:
    feature = builder.settings(tolerance=0.01).projection(
        extend=True, project_curves_on_face=True
    ).commit_feature()
```

## NX verification

Builder configuration was exercised for all 15 classes. Successful commits were verified for section curves, fitted curves, isoparametric curves, law curves, divided faces and embossing. The trim and wrap commit tests currently report NX boundary and tangent-plane errors and are marked as expected failures. Other operations have configuration coverage and still need representative geometry for commit verification. NX requires valid Siemens licensing and geometrically compatible selections.
