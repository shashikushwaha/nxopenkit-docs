# Additional NX modeling features

Import the feature classes from `nxopenkit`. Each factory returns a builder.
Chain optional settings and call `commit_feature()`. A context manager releases
the builder if configuration is abandoned. `nx_builder` exposes the active NX
builder for advanced use and raises after closure.

Lengths and tolerances use work-part units. Numeric values and supported NX
expression strings can be supplied for dimensional inputs. Geometry arguments
use NXOpenKit wrappers, and point coordinates use `Point3d`.

| Feature | Factory and configuration |
| --- | --- |
| Point set | `PointSetFeature.create_by_curves(curves, count)` distributes points by equal arc length. `settings` controls associativity and grouping. |
| Text | `TextFeature.create_planar(text, coordinate_system, height)`. `settings` controls associativity and print marking. |
| Mirror curve | `MirrorCurveFeature.create_by_plane(curves, plane)` accepts a datum plane or planar face. |
| Mirror face | `MirrorFaceFeature.create_by_plane(faces, plane)` accepts a datum plane or planar face. |
| Unsew | `UnsewFeature.create_by_faces(faces)`. Set `keep_original` and `separate_faces` in `settings`. |
| Refit face | `RefitFaceFeature.create_by_face(face).fit_to(targets)`. Set copy creation and smoothing with `settings`. |
| Resize face | `ResizeFaceFeature.create_by_diameter(faces, diameter)` resizes supported faces. |
| Resize plane | `ResizePlaneFeature.create_by_corners(plane, corners)` takes four Point3d corners. Set `resize_during_update` with `settings`. |
| Radiate face | `RadiateFaceFeature.create_by_offset(faces, reference, distance)`. Use `settings(reverse=True)` to reverse direction. |
| Tangent | `TangentFeature.create_by_faces(motion_face, stationary_face, moving_faces)`. Optionally use `through_point(point)` with a Point wrapper. |
| Perpendicular | `PerpendicularFeature.create_by_faces(motion_face, stationary_face, moving_faces)`. Optionally use `through_point(point)`. |
| Circular blend curve | `CircularBlendCurveFeature.create_by_radius(first, second, radius)`. `settings` controls associativity and tolerance. |
| Combined projection | `CombinedProjectionFeature.create_by_curves(first, second, first_direction, second_direction)` uses two curve lists and Direction wrappers. |
| Extension | `ExtensionFeature.create_by_length(edge, length)`. `settings` controls tolerance. |
| Snip surface | `SnipSurfaceFeature.create_by_plane(face, plane)`. Select the region with `region(point, keep_opposite=False)`. |
| Join curves | `JoinCurvesFeature.create_by_curves(curves)`. `settings` controls degree, segments and tolerance. |
| Emboss body | `EmbossBodyFeature.create_by_bodies(target, tool)` requires distinct bodies. `settings` controls retention, trimming and clearance. |
| Ribbon | `RibbonFeature.create_by_offset(profile, direction, distance)`. `settings` controls reversal and tolerance. |
| Flow blend | `FlowBlendFeature.create_by_edges(edges)`. `settings` controls trimming, patching and tolerance. |
| Styled sweep | `StyledSweepFeature.create_by_sections(sections, guide)` takes lists of curves for each section and a guide curve list. `settings` controls position and angle tolerances. |

## Example

```python
from nxopenkit import PointSetFeature

with PointSetFeature.create_by_curves([curve], 10) as builder:
    feature = builder.settings(associative=True, group=True).commit_feature()
```

## Verification

Builder configuration was exercised in NX for all 20 classes. Point set, text
and join curves also have successful NX commit tests. The remaining operations
need suitable model geometry for commit verification. NX can reject incompatible
selections or settings during commit. A valid Siemens NX environment and license
are required.
